#!/usr/bin/env bash
# Builds the browser version of the game with pygbag (Pygame -> WebAssembly).
# Used by Cloudflare Workers Builds; output goes to FreeCoding/build/web.
set -euo pipefail

python -m pip install --quiet "pygbag==0.9.2"
python -m pygbag --build --ume_block 0 --title "Flappy Cosmo" FreeCoding

cp deploy/_headers FreeCoding/build/web/_headers
