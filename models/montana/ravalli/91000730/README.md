---
nrhp_ref: '91000730'
nrhp_refs_all:
- '91000730'
name: Caple, W. T., House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 210 Church St.
gers_id: 1a0f140e-b169-4608-ad10-863282057224
status: finished
publishable: true
held_reason: null
lon: -114.0915459
lat: 46.5104801
eave_height_m: 5.48
total_height_m: 8.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000730
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate: OSM footprint (14 pts, 18.9x14.9m) merges main house + porch + rear addition
    + deck/pergola. Modeled as those separate parts in footprint orientation (~-4 degrees); the polygon''s
    southward SE strip is open deck/pergola, not solid house mass, so model does not fill the full polygon.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000730.py
model_file: models/montana/ravalli/models-by-gers/1a0f140e-b169-4608-ad10-863282057224.gltf
index: models/montana/ravalli/index.yaml
---

# 91000730 — Caple, W. T., House

210 Church St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1a0f140e-b169-4608-ad10-863282057224`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000730.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- front-facing gambrel roof that is bisected by cross gambrel dormers
- full-width engaged front porch is supported by four Doric columns set on wooden piers
- Two additional columns support the projecting centered pedimented entablature over the wide, concrete front steps
- main entrance is located south of center, and the door is glazed with oval beveled glass
- three 1-over1 double hung windows centered on the second story of the facade above the projecting porch pediment
- bay window is centered under the gambrel end of the first story on the south elevation

## Footprint mismatch

Moderate: OSM footprint (14 pts, 18.9x14.9m) merges main house + porch + rear addition + deck/pergola. Modeled as those separate parts in footprint orientation (~-4 degrees); the polygon's southward SE strip is open deck/pergola, not solid house mass, so model does not fill the full polygon.

## Gaps

- Heights by photo proportion (gambrel eave 3.55, break 6.1, ridge 8.35); Overture ML height 5.48m is a roof-mean and manifest total 7.85m is superseded.
- Rear addition/deck/pergola extents approximated from text + photo p.1 edge; south strip of footprint polygon left open.
- Porch spindle balustrade and lattice approximated as solid low panels/skirt.
- No chimney modeled: none described or visible in photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
