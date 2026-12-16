#!/usr/bin/env bash
# Builds the browser version of the game with pygbag (Pygame -> WebAssembly).
# Used by Cloudflare Workers Builds; output goes to FreeCoding/build/web.
set -euo pipefail

python -m pip install --quiet "pygbag==0.9.2"
python -m pygbag --build --ume_block 0 --title "Flappy Cosmo" FreeCoding

WEB=FreeCoding/build/web
cp deploy/_headers "$WEB/_headers"

# Fit-to-screen and "tap to start" tweaks for phones (see deploy/mobile.js)
cp deploy/mobile.js "$WEB/mobile.js"
sed -i 's|</body>|<script src="mobile.js"></script></body>|' "$WEB/index.html"
grep -q 'mobile.js' "$WEB/index.html"
