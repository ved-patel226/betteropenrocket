#!/bin/sh
# Vercel build: copy the page and pull the OpenRocket jar (kept out of git; 83 MB).
set -e
rm -rf public && mkdir -p public
cp -r index.html lib public/
curl -fsSL -o public/OpenRocket-24.12.jar \
  https://github.com/openrocket/openrocket/releases/download/release-24.12/OpenRocket-24.12.jar
ls -la public
