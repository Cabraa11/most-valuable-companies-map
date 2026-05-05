# GlobalCAP - World's Most Valuable Companies Map

GlobalCAP is an interactive map that visualizes where the world's most valuable public and private companies are headquartered.

The project is designed to make company valuation data more intuitive by connecting value to geography. Instead of reading static lists, users can explore concentrations of economic power by location, company type, and individual company profiles.

## Purpose and Utility

- Show where global economic value is concentrated.
- Provide a fast visual way to explore high-value companies.
- Make it easy to search and inspect company details (valuation, location, leadership, founders).

## Tech Stack

- Single-page `index.html` app (HTML, CSS, vanilla JavaScript)
- Google Maps JavaScript API
- Small shell build step for deployment key injection (`build.sh`)

## Project Structure

- `index.html` - main app source with map UI and embedded company dataset
- `build.sh` - injects Maps API key into a deploy artifact
- `dist/` - generated deployment output (gitignored)
- `netlify.toml` - Netlify build and publish settings
- `merge_grok_into_map.py` - helper script for data merge/update workflows

## Local Development

1. Open `index.html` directly in a browser for UI work.
2. For a fully working map, replace the placeholder with a restricted test key locally (do not commit), or generate `dist/index.html` via build with an environment variable.

Build command:

```bash
GOOGLE_MAPS_API_KEY="your-restricted-key" ./build.sh
```

This generates `dist/index.html` with the key injected.

## Deployment

### Netlify

- Build command: `./build.sh`
- Publish directory: `dist`
- Required environment variable: `GOOGLE_MAPS_API_KEY`

Set `GOOGLE_MAPS_API_KEY` in Netlify site settings before deploying.
