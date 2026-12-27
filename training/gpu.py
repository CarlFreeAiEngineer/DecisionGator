"""On a Linux machine with an NVIDIA card, run training with the PyTorch that can use it.

`uv run` installs the processor-only PyTorch on Linux, because the ordinary one adds 5 GB of NVIDIA packages and most
machines that run this project's code have no such card. Training calls use_gpu_torch() first: if there is a card, it
starts the same command again with the `training-gpu` packages, so nobody has to know about them.
"""
import os
import shutil
import subprocess
import sys

MARK = 'DECISIONGATOR_GPU_TORCH'


def restart_command(argv, torch_version, has_card, platform=sys.platform, already=False):
    """The command to start instead of this one, or None to go on as we are."""
    if platform != 'linux' or already or not has_card or '+cpu' not in torch_version:
        return None
    return ['uv', 'run', '--no-default-groups', '--group', 'training-gpu', 'python', *argv]


def has_nvidia_card():
    if not shutil.which('nvidia-smi'):
        return False
    result = subprocess.run(['nvidia-smi', '-L'], capture_output=True, text=True)
    return result.returncode == 0 and 'GPU' in result.stdout


def use_gpu_torch():
    if sys.platform != 'linux':
        return
    from importlib.metadata import version
    command = restart_command(sys.orig_argv[1:], version('torch'), has_nvidia_card(), already=MARK in os.environ)
    if command is None:
        return
    if not shutil.which('uv'):
        raise SystemExit('This machine has an NVIDIA card, but the installed PyTorch cannot use it. Install uv and run: '
                         + ' '.join(command))
    print('NVIDIA card found: installing the PyTorch that can use it (about 3 GB, once).', flush=True)
    os.environ[MARK] = '1'
    os.execvp('uv', command)
