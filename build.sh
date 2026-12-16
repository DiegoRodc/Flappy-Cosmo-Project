#!/usr/bin/env bash
# Builds the browser version of the game with pygbag (Pygame -> WebAssembly).
# Used by Cloudflare Workers Builds; output goes to FreeCoding/build/web.
set -euo pipefail

python -m pip install --quiet "pygbag==0.9.2"
# Browsers (phones especially) need one tap before the game can start, so
# keep pygbag's default "tap to start" prompt instead of a blank screen.
python -m pygbag --build --title "Flappy Cosmo" FreeCoding

cp deploy/_headers FreeCoding/build/web/_headers
