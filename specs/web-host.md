# The web host for DecisionGator.com

Since 2026-12-16 the site is served by contabix (`ssh ace@ordinarydata.com`, 154.12.248.173), from `/home/ace/domains/decisiongator.com/`. Until then it was ClawdBix (62.84.178.253, `/var/www/textautomationlib/DecisionGator/`), which was lost with no backup; the site was rebuilt from this repository's `website/` and the release files kept in a maintainer's `released/` folder. The domain's DNS is at Cloudflare.

## The folder

- The pages from `website/` at the top, put there by `uv run code/publish_released.py --site-only` (see [../website/README.md](../website/README.md)).
- `news/`, built on the host from `~/DecisionGatorNews` by the same deploy (and by cron, once installed).
- `files/<version>/`: the release bundles, each with its `SHA256SUMS.txt`, put there by `publish_released.py --version X.Y.Z`. Published: `0.4.1`, `evidence-check-0.1`, `evidence-check-0.2`. `0.4.0` (float16) was on ClawdBix only and is gone; republish it from a copy if anyone needs it.

## The Caddy rules

The server's rules are not deployed from this repository, so they are kept here: if the host is lost again, this is what to put back. On contabix they sit near the top of the catch-all `https://` block of `/etc/caddy/Caddyfile`, before the `@ace_domain` handler, and `decisiongator.com` and `www.decisiongator.com` are in the on-demand TLS allow list. The catch-all already sends `www.` to the bare name.

```
	# --- DecisionGator.com (static files in ~/domains/decisiongator.com, deployed by
	# DecisionGator's code/publish_released.py; rules in its specs/web-host.md).
	# no-store: the weights are too large for a browser's cache and page updates
	# show at once (the try page keeps the model with its own service worker).
	# Cross-origin isolation lets the browser demo use every CPU core.
	# A page asked for with Accept: text/markdown gets its Markdown source.
	@dgdomain host decisiongator.com
	handle @dgdomain {
		root * /home/ace/domains/decisiongator.com
		header Cache-Control no-store
		header Cross-Origin-Opener-Policy same-origin
		header Cross-Origin-Embedder-Policy require-corp
		@dgmd_home {
			path /
			header Accept *text/markdown*
		}
		rewrite @dgmd_home /index.md
		@dgmd_facts {
			path /facts.html
			header Accept *text/markdown*
		}
		rewrite @dgmd_facts /facts.md
		@dgmdnews {
			path /news/ /news/*/
			header Accept *text/markdown*
		}
		rewrite @dgmdnews {path}index.md
		@dgmd_text path *.md
		header @dgmd_text Content-Type "text/markdown; charset=utf-8"
		file_server
	}
```

No `browse`: a release folder shows no listing (`files/index.html` covers `/files/` itself).

Visit counting ([marketing.md](marketing.md)) also needs a `log decisiongator` block (`hostnames decisiongator.com`, file `/var/log/caddy/decisiongator.log`, mode 0640, 10 MiB, `roll_at 00:00`, keep 1, 48h, as in MarkMan's [measurement.md](../../MarkMan/specs/measurement.md), "A static site") and `decisiongator.com` added to the exceptions of `@not_logged`.
