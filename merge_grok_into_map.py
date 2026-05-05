#!/usr/bin/env python3
"""Merge Grok research data (asdfñlkajs.json) into spotify_top100_map.html.
   Preserves spotify_url from the current map (by rank)."""
import json
import os

DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(DIR, "spotify_top100_map.html")
GROK_PATH = os.path.join(DIR, "asdfñlkajs.json")

def main():
    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    start_marker = "const artists = "
    end_marker = "\n\nlet map"
    idx = html.find(start_marker)
    idx_end = html.find(end_marker)
    if idx == -1 or idx_end == -1:
        raise SystemExit("Could not find artists array boundaries in HTML")

    chunk = html[idx + len(start_marker) : idx_end].strip()
    if chunk.endswith(";"):
        chunk = chunk[:-1]
    current_artists = json.loads(chunk)
    url_by_rank = {a["rank"]: a["spotify_url"] for a in current_artists}

    with open(GROK_PATH, "r", encoding="utf-8") as f:
        raw = f.read()
    # File may be multiple concatenated JSON arrays (e.g. one per batch)
    raw = raw.strip()
    if raw.startswith("["):
        # Split by "]\n[" or "]\n\n[" to get separate array strings, then parse each
        raw_sep = raw.replace("]\n\n[", "]\nSEP\n[").replace("]\n[", "]\nSEP\n[")
        parts = raw_sep.split("\nSEP\n")
        grok = []
        for p in parts:
            grok.extend(json.loads(p))
    else:
        grok = json.loads(raw)
    grok.sort(key=lambda a: a["rank"])
    if len(grok) != 100:
        raise SystemExit(f"Expected 100 artists from Grok file, got {len(grok)}")

    for a in grok:
        a["spotify_url"] = url_by_rank.get(a["rank"], "#")

    new_json = json.dumps(grok, indent=2, ensure_ascii=False)
    new_html = (
        html[:idx]
        + "const artists = "
        + new_json
        + ";\n\nlet map"
        + html[idx_end + len(end_marker) :]
    )
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(new_html)
    print("Updated spotify_top100_map.html with Grok data (100 artists, spotify_url preserved).")

if __name__ == "__main__":
    main()
