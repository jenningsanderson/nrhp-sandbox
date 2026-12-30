---
nrhp_ref: '91000803'
nrhp_refs_all:
- '91000803'
name: Soap Creek School
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 37465 Soap Creek Rd.
gers_id: 6901739b-34ef-4f5c-a2b3-1d51c4f54bf6
status: held
publishable: false
held_reason: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only
  footprint
lon: -123.2796655
lat: 44.6603484
eave_height_m: 3.35
total_height_m: 6.800000000000001
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000803.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000803.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000803
quality:
  verdict: held
  held_reason: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only
    footprint
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: queue area 120m2 vs text school 8.6x5.5=47m2 excl porches
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD for footprint rematch (machine-readable held flag set).
    | Verdict: HELD preserved for footprint rematch. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000803.py
model_file: models/oregon/benton/models-by-gers/6901739b-34ef-4f5c-a2b3-1d51c4f54bf6.gltf
index: models/oregon/benton/index.yaml
---

# 91000803 — Soap Creek School

37465 Soap Creek Rd., Corvallis, Benton County, Oregon.

Status **held** — held: footprint hexagon merges school+porches+woodshed, 2.5x true area; rematch to school-only footprint. GERS `6901739b-34ef-4f5c-a2b3-1d51c4f54bf6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000803.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

queue area 120m2 vs text school 8.6x5.5=47m2 excl porches

## Gaps

- HELD: queue footprint 18.5x13.1m hexagon 120m2 merges school+porches+woodshed (~2.5x true 47m2); school modelled at text dimensions at footprint centroid, not footprint-shaped
- Detached woodshed/outhouses (contributing) not modelled - single GERS packet is school only
- Eave/ridge from 10'3 interior ceiling + photo proportion

## Judge / review summary

Review verdicts: Verdict: HELD for footprint rematch (machine-readable held flag set). | Verdict: HELD preserved for footprint rematch. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000803 Soap Creek School, Corvallis — REVIEW**

Sources: Text (29pp) read, Photos (30pp, first 9) viewed. GERS 6901739b-34ef-4f5c-a2b3-1d51c4f54bf6.
HELD: queue footprint 18.5x13.1m hexagon 120m2 merges school+porches+woodshed; text school is 8.6x5.5m=47m2. Modelled at true text dimensions at footprint centroid: red shiplap/white trim, gable shingle roof, south bank of 5 tall windows, west front porch+railings+steps, east back porch, louvred bell tower w/ pyramidal cap, chimney.
Render1: front-on, louvres invisible. Fixed az295 (front+south bank), louvres enlarged, chimney reduced.
Render2 vs photo: matches front/south elevations; minor painter artifact (north window through roof).
Verdict: HELD for footprint rematch (machine-readable held flag set).

### Independent review (iteration 3, 2026-12-27; reviewer did not sculpt)
Re-read cache Text, viewed Photos, render2, script and metadata.
Largest discrepancy: Two tall north windows contradicted text/inventory (no main-room north windows); south bank spanned nearly whole wall vs text bank 15ft wide x 6.5ft high.
Fix: Removed tall north windows, kept small north ante-room window per text; south bank rebuilt as contiguous five at text bank dimensions plus small south ante-room window.
Render3 viewed: fix reads correctly at render scale; remaining painter-sort artifacts in the 2D preview (far-wall/roof triangles) are preview artifacts, not added geometry. Gaps/held status in metadata unchanged except as noted.
Verdict: HELD preserved for footprint rematch.
