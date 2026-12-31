#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Publish the C# packages on our own site, as a package source that .NET's tools can install from.

A NuGet source can be plain files: an index that names two addresses. Under one are the packages and
the list of their versions, which `dotnet restore` reads; under the other is a description of each
version, without which `dotnet add package NAME` fails unless the reader types a version. Why it exists, how to use it
and how it is tested: specs/nuget.md.

  uv run code/publish_nuget_feed.py FOLDER_WITH_NUPKG_FILES --out /tmp/feed    # build it, send nothing
  uv run code/publish_nuget_feed.py FOLDER_WITH_NUPKG_FILES                    # build it and publish it

A version that is already published is never replaced: NuGet keeps a package forever once it has it.
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

SITE = 'https://DecisionGator.com/nuget/'
HOST = 'ace@ordinarydata.com'
REMOTE_DIR = '/home/ace/domains/decisiongator.com/nuget'
# Our packages come only from our source and all others only from nuget.org, so nobody can slip in
# a package of the same name there.
CONFIG = f'''<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <packageSources>
    <clear />
    <add key="nuget.org" value="https://api.nuget.org/v3/index.json" protocolVersion="3" />
    <add key="DecisionGator" value="{SITE}index.json" protocolVersion="3" />
  </packageSources>
  <packageSourceMapping>
    <packageSource key="nuget.org"><package pattern="*" /></packageSource>
    <packageSource key="DecisionGator">
      <package pattern="DecisionGator" />
      <package pattern="DecisionGator.*" />
    </packageSource>
  </packageSourceMapping>
</configuration>
'''


def published(path):
    """The bytes at SITE + path, or None when it is not there. Any other failure stops the run."""
    try:
        request = urllib.request.Request(SITE + path, headers={'User-Agent': 'curl/8 (publish_nuget_feed.py)'})
        with urllib.request.urlopen(request, timeout=60) as answer:
            return answer.read()
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def describe(root, name, version):
    """What NuGet's tools read about one version, from the package's own .nuspec."""
    plain = lambda element: element.tag.split('}')[-1]
    field = {plain(e): e.text for e in root.iter()}
    groups = [{'targetFramework': group.get('targetFramework'),
               'dependencies': [{'id': d.get('id'), 'range': d.get('version')} for d in group]}
              for group in root.iter() if plain(group) == 'group' and group.get('targetFramework')]
    content = f'{SITE}{name}/{version}/{name}.{version}.nupkg'
    return {'@id': f'{SITE}about/{name}/index.json#{version}', 'packageContent': content, 'catalogEntry': {
        '@id': f'{SITE}about/{name}/index.json#{version}-entry', 'id': field['id'], 'version': version, 'listed': True,
        'authors': field['authors'], 'description': field['description'], 'projectUrl': field['projectUrl'],
        'licenseExpression': field['license'], 'tags': field['tags'].split(), 'dependencyGroups': groups,
        'packageContent': content}}


def build(packages, out):
    versions, details = {}, {}
    for package in packages:
        with zipfile.ZipFile(package) as archive:
            spec = next(n for n in archive.namelist() if n.endswith('.nuspec') and '/' not in n)
            nuspec = archive.read(spec)
        root = ET.fromstring(nuspec)
        field = {e.tag.split('}')[-1]: e.text for e in root.iter()}
        name, version = field['id'].lower(), field['version'].lower()
        if not re.fullmatch(r'\d+\.\d+\.\d+(-[0-9a-z.-]+)?', version):
            sys.exit(f'{package.name}: version {version} is not in the plain form NuGet looks for')
        if name not in versions:
            listed = published(f'{name}/index.json')
            versions[name] = json.loads(listed)['versions'] if listed else []
            before = published(f'about/{name}/index.json')
            details[name] = json.loads(before)['items'][0]['items'] if before else []
        if version in versions[name]:
            before = published(f'{name}/{version}/{name}.{version}.nupkg')
            if before is None or hashlib.sha256(before).digest() != hashlib.sha256(package.read_bytes()).digest():
                sys.exit(f'{name} {version} is already published with other contents; give it a new version')
        else:
            versions[name].append(version)
        folder = out / name / version
        folder.mkdir(parents=True)
        shutil.copy(package, folder / f'{name}.{version}.nupkg')
        (folder / f'{name}.nuspec').write_bytes(nuspec)
        details.setdefault(name, []).append(describe(root, name, version))
        print(f'{name} {version}: {package.stat().st_size / 1e6:.1f} MB')
    for name, all_versions in versions.items():
        all_versions.sort(key=lambda v: ([int(n) for n in v.split('-')[0].split('.')], '-' not in v, v))
        (out / name / 'index.json').write_text(json.dumps({'versions': all_versions}) + '\n')
        leaves = {leaf['catalogEntry']['version']: leaf for leaf in details[name]}  # a version published again: the new words
        address = f'{SITE}about/{name}/index.json'
        page = {'@id': f'{address}#page', 'count': len(all_versions), 'lower': all_versions[0], 'upper': all_versions[-1],
                'items': [leaves[v] for v in all_versions]}
        (out / 'about' / name).mkdir(parents=True)
        (out / 'about' / name / 'index.json').write_text(json.dumps({'@id': address, 'count': 1, 'items': [page]}, indent=1) + '\n')
    index = {'version': '3.0.0', 'resources': [
        {'@id': SITE, '@type': 'PackageBaseAddress/3.0.0', 'comment': 'Where the packages are'},
        {'@id': f'{SITE}about/', '@type': 'RegistrationsBaseUrl/3.6.0', 'comment': 'What each version is'}]}
    (out / 'index.json').write_text(json.dumps(index, indent=2) + '\n')
    (out / 'nuget.config').write_text(CONFIG)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('folder', type=Path, help='the .nupkg files, from the workflow nuget-package.yml')
    parser.add_argument('--out', type=Path, help='build here and do not publish')
    parser.add_argument('--host', default=HOST)
    args = parser.parse_args()
    packages = sorted(args.folder.glob('*.nupkg'))
    if not packages:
        sys.exit(f'no .nupkg files in {args.folder}')
    if args.out:
        args.out.mkdir(parents=True)
        build(packages, args.out)
        return
    with tempfile.TemporaryDirectory() as folder:
        out = Path(folder)
        build(packages, out)
        # the packages first, the lists that name them last
        for extra in (['--exclude=index.json'], []):
            subprocess.run(['rsync', '-rpcz', '--chmod=ugo=rwX,go-w', *extra, f'{out}/', f'{args.host}:{REMOTE_DIR}/'], check=True)
    print(f'published to {SITE}index.json')


if __name__ == '__main__':
    main()
