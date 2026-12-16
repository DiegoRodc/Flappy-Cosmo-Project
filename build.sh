#!/usr/bin/env bash
# Builds the browser version of the game with pygbag (Pygame -> WebAssembly).
# Used by Cloudflare Workers Builds; output goes to FreeCoding/build/web.
set -euo pipefail

python -m pip install --quiet "pygbag==0.9.2"
python -m pygbag --build --ume_block 0 --title "Flappy Cosmo" FreeCoding

WEB=FreeCoding/build/web
cp deploy/_headers "$WEB/_headers"

# "Tap to start" hint for phones (see deploy/tap-hint.js)
cp deploy/tap-hint.js "$WEB/tap-hint.js"
sed -i 's|</body>|<script src="tap-hint.js"></script></body>|' "$WEB/index.html"
grep -q 'tap-hint.js' "$WEB/index.html"
