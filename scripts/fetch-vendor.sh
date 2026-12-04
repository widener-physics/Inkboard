#!/usr/bin/env bash
# Downloads the exact library versions Inkboard bundles into vendor/ (needed only if you rebuild public/index.html).
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf vendor && mkdir -p vendor/mj vendor/pdfjs vendor/font && cd vendor
npm pack --silent mathjax@3.2.2 pdfjs-dist@4.10.38 @fontsource/patrick-hand@5.3.0
tar xzf mathjax-3.2.2.tgz -C mj
tar xzf pdfjs-dist-4.10.38.tgz -C pdfjs
tar xzf fontsource-patrick-hand-5.3.0.tgz -C font
echo "vendor/ is ready. Now run: python3 build.py"
