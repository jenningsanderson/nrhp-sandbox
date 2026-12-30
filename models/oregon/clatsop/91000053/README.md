---
nrhp_ref: '91000053'
nrhp_refs_all:
- '91000053'
name: Union Fishermen's Cooperative Packing Company Alderbrook Station
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 4900 Ash St.
gers_id: 63c93b01-b722-4e89-95d7-3f58f3127e94
status: held
publishable: false
held_reason: 'merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one Overture
  polygon'
lon: -123.7825473
lat: 46.1967987
eave_height_m: 9.7
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000053
quality:
  verdict: held
  held_reason: 'merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one
    Overture polygon'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint 909m2 L-shape vs netshed documented 18x30m; south leg is separate contributing
    mass
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD — merged footprint (3 contributing buildings in one
    polygon) | Verdict: **HELD preserved — merged footprint (3 contributing buildings in one polygon)
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000053.py
model_file: models/oregon/clatsop/models-by-gers/63c93b01-b722-4e89-95d7-3f58f3127e94.gltf
index: models/oregon/clatsop/index.yaml
---

# 91000053 — Union Fishermen's Cooperative Packing Company Alderbrook Station

4900 Ash St., Astoria, Clatsop County, Oregon.

Status **held** — held: merged footprint: 3 contributing buildings (netshed+boathouse/shop+cabin/pier) in one Overture polygon. GERS `63c93b01-b722-4e89-95d7-3f58f3127e94`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 909m2 L-shape vs netshed documented 18x30m; south leg is separate contributing mass

## Gaps

- HELD: Overture footprint L merges netshed + machine shop + cabin/pier (3 contributing buildings in one polygon); modelled as distinct masses but not publishable as single building
- Boat-lift (20x33ft, NW corner) and pier/net-rack extent not separately massed; cabin additions simplified

## Judge / review summary

Review verdicts: Verdict: **HELD — merged footprint (3 contributing buildings in one polygon) | Verdict: **HELD preserved — merged footprint (3 contributing buildings in one polygon) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000053 — Union Fishermen's Cooperative Packing Company Alderbrook Station — REVIEW**

Verdict: **HELD — merged footprint (3 contributing buildings in one polygon)**
Script: `pipeline/manual/91000053.py` · Renders: render1, render2 (viewed)
Sources: Wikipedia + Wikimedia 2012 netshed photo viewed (substitute). Nomination PDFs were NOT in `conflation/oregon/cache/` and NPS was not fetched per instruction; substitute sources are labelled in metadata materials. No claim of nomination photo review.

### Evidence used
3-story 60x100ft netshed on pilings; weathered red-brown vertical siding; gambrel-clipped ends; 3 rows small white-trim windows; pier/boardwalk; separate boathouse/shop + cabin

### Iterations (render vs substitute photo)
Render1: roof too dark, boathouse leg disconnected, windows small. Fix: lighter roof, wider connector mass, larger windows. Render2: gambrel end + 3 window rows read vs photo; south leg distinct.

### Gaps / held reason
Nomination cache ABSENT (conflation/oregon/cache/91000053-Text/Photos.pdf not present), NPS not fetched — nomination NOT read/photo-reviewed. Boathouse roof/cabin/pier extent unverified. Overture heightM 5.23 contradicts 3 stories.

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **HELD preserved — merged footprint (3 contributing buildings in one polygon)**
Sources now in cache: Nomination Text Sec.7-8 read; Photos pp.1-20 viewed (photos 1-10). This supersedes the sculptor's cache-absent/substitute-only claim above.
Render2 viewed vs nomination; largest discrepancies fixed, script rerun as iteration 3, render3 viewed:
- Netshed gambrel roof (ridge 13.9) replaced with shallow gable (eave 9.7/ridge 11.7) per photos 1/2/6; NE corrugated-metal roof section on north slope only
- Windows resized to documented 3x4.5ft, one per bay; pilings added at river edges
- South leg split into gable-end machine shop (36x36ft) + light shiplap cabin SE of shop with stove pipe/door (photos 2/4), replacing dark connector mass
Remaining gaps: Boat-lift NW and pier/net racks not separately massed; cabin additions simplified. Render3 painter shows north metal slope/interior wall through roof (artifact).
