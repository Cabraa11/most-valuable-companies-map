#!/bin/bash
set -e

echo "Building GlobalCAP..."
mkdir -p dist

# Replace placeholder key with deployment environment variable
sed "s|__GOOGLE_MAPS_API_KEY__|${GOOGLE_MAPS_API_KEY}|g" \
    index.html > dist/index.html

echo "Done. Output: dist/index.html"
