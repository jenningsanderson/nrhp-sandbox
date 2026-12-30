---
nrhp_ref: '06000040'
nrhp_refs_all:
- '06000040'
name: Shelby Town Hall
state: montana
county: Toole
county_slug: toole
city: Shelby
address: 100 Montana Ave.
gers_id: 58c0271b-3772-47ec-b390-1a041a3ebff8
status: finished
publishable: true
held_reason: null
lon: -111.85490460000001
lat: 48.504585199999994
eave_height_m: 3.34
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000040
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM rectangle 10.3x13.78m includes the narrower east addition; main/addition
    split (11.0m main + addition) and addition width are interpretation of text+photos. Footprint otherwise
    fits.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000040.py
model_file: models/montana/toole/models-by-gers/58c0271b-3772-47ec-b390-1a041a3ebff8.gltf
index: models/montana/toole/index.yaml
anchor:
  lon: -111.85490460000001
  lat: 48.504585199999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000af5fb01bb6f65bc01971016894404840d369dd06b5f65bc0d619df179740484078d0ecbab7f65bc00b2769fe9840484054c6bfcfb8f65bc01efaee5696404840af5fb01bb6f65bc01971016894404840
  bbox:
  - -111.85503
  - 48.504529
  - -111.854799
  - 48.504669
  index_anchor_offset_m: 1.74
---

# 06000040 — Shelby Town Hall

100 Montana Ave., Shelby, Toole County, Montana.

Status **finished**. GERS `58c0271b-3772-47ec-b390-1a041a3ebff8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular Shelby Town Hall
- wood framing rests on a concrete wall foundation, and is covered by stucco
- Painted white with Williamsburg blue highlights
- full daylight basement at the north (side) and east (rear) elevations
- Four decorative pilasters are spaced evenly across the facade
- pilasters extend beyond the short parapet wall at the roofline and effectively divide the elevation into three bays

## Footprint mismatch

Minor: OSM rectangle 10.3x13.78m includes the narrower east addition; main/addition split (11.0m main + addition) and addition width are interpretation of text+photos. Footprint otherwise fits.

## Gaps

- Sign lettering not modeled (panel geometry only, no photo textures).
- West ramp simplified; steps modeled, ramp omitted. Kiosk in p.1 foreground is not part of building, excluded.
- Model base is daylight-basement grade; west facade grade is higher in reality (sloping lot), so stoop/basement exposure differs by side.
- Parapet 6.9m/pilaster caps 7.7m from basement grade by photo proportion; Overture ML 3.34m rejected as too low.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
