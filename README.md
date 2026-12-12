# Amanet (Аманет) — Cultural Heritage Map of Macedonia

A local interactive prototype for preserving and exploring cultural heritage across the regions and villages of North Macedonia—including historical photos, oral audio stories, videos, and descriptions of how landmarks and families looked in the past.

## Features in This Prototype
- **Interactive Map of North Macedonia**: Built with Leaflet + marker clustering (plus an automatic offline SVG map fallback), covering all 8 regions and quick-jump village coordinates.
- **Zoom-Aware Category Pins**: One pin per location at the overview; zoom in and the location splits into one pin per heritage category, and each category pin opens all of its photos, audio, video, and stories.
- **Rich Heritage Entries**: Photos, audio recordings, and videos paired with historical descriptions and *"How it looked in the past"* notes.
- **Community Submissions**: Click anywhere on the map (or select a village) to pin a location and upload images, audio, or video files.
- **Moderator Approval Queue**: Every new submission enters a `pending` queue so moderators can review media and descriptions before approving them onto the public map.
- **Bilingual UI**: Switch between English and Macedonian (`EN / MK`).

## Run Locally
Requires Python 3.10+ (tested on Python 3.14, zero third-party packages required):

```powershell
python server.py
```

Then open http://127.0.0.1:8000 in your browser.

## Run Tests

```powershell
python -m unittest discover -s tests -v
```
