---
nrhp_ref: '93001144'
nrhp_refs_all:
- '93001144'
name: Outlook Depot
state: montana
county: Sheridan
county_slug: sheridan
city: Outlook
address: S of western edge of Marr St., S of Block 10
gers_id: 5b038b93-1659-48cf-a021-5812f93dc8d7
status: finished
publishable: true
held_reason: null
lon: -104.77750345299995
lat: 48.88568556700005
eave_height_m: 5.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001144
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001144.py
model_file: models/montana/sheridan/models-by-gers/5b038b93-1659-48cf-a021-5812f93dc8d7.gltf
index: models/montana/sheridan/index.yaml
---

# 93001144 — Outlook Depot

S of western edge of Marr St., S of Block 10, Outlook, Sheridan County, Montana.

Status **finished**. GERS `5b038b93-1659-48cf-a021-5812f93dc8d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001144 Outlook Depot — manual review**

- GERS: `5b038b93-1659-48cf-a021-5812f93dc8d7`  City: Outlook
- Script: `pipeline/manual/93001144.py`  Model: `models/montana/by-gers/5b038b93-1659-48cf-a021-5812f93dc8d7/model.gltf` (71600 bytes, 456 tris, eave 5.9m total 8.6m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photos 1-3 (E+S, S elevation, trackside).
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: 48x24ft, east 2-story/west freight 1-story, yellow clapboard brown trim, red asphalt gable, windowed bay facing track, freight doors no other fenestration
- Photos1-3: separate east/west roof heights, south upper 3, east gable 2+2, bay, platform, chimney

### Iteration (render vs photo)
Render1: hip-like gable wrap, fan-opening bowties, north view hid bay/platform, 4 south-upper windows. Fixed: true gable planes, solid box openings, south/east azimuth, 3 south-upper, bay+platform+freight doors visible.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 19.7x12.2m stepped incl. platform vs text 14.6x7.3m; scaled to text, centroid/axis rooted

### Gaps / inference (labeled)
- West end fenestration inferred
- Privy not modeled (separate feature)
- Bracket/dormer simplified

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/93001144.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Freight doors 2S+1N -> 1S+1N (text: two service doors total; photo2 one south); removed invented west-end window (freight: no other fenestration); north lower window/door order swapped to photo4; added labeled non-historic north vestibule; vent moved to ridge. Render3 vs photos1/2: south upper 3, bay, door east, one freight door, east gable 2+2 all match.
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
