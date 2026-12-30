---
nrhp_ref: 01000936
nrhp_refs_all:
- 01000936
name: Meier and Frank Delivery Depot
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1417 NW Everett
gers_id: e3192cad-5c62-4e25-a444-647d284268ac
status: finished
publishable: true
held_reason: null
lon: -122.68585848000001
lat: 45.52544852
eave_height_m: 17.2
total_height_m: 20.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000936
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable. | Verdict: **publishable**. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/01000936.py
model_file: models/oregon/multnomah/models-by-gers/e3192cad-5c62-4e25-a444-647d284268ac.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68585848000001
  lat: 45.52544852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ed0c535beaab5ec0a55c2beb48c346405ff64608eaab5ec06796a9ee36c3464018ba6d3addab5ec0a8e15b5837c34640a6d0798dddab5ec0e0a2ee5e49c34640ed0c535beaab5ec0a55c2beb48c34640
  bbox:
  - -122.686179
  - 45.5251139
  - -122.6853777
  - 45.5256766
  index_anchor_offset_m: 8.64
---

# 01000936 — Meier and Frank Delivery Depot

1417 NW Everett, Portland, Multnomah County, Oregon.

Status **finished**. GERS `e3192cad-5c62-4e25-a444-647d284268ac`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000936.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Penthouse/tank-room exact positions not documented in text/photos - placed center/SE, labelled inference
- Bronze lettering represented as band, not lettered; sash muntin grid simplified
- Render1 viewed: massing/bay rhythm/base match photo; canopy+entrance faint, penthouse oversize - canopy lightened/thickened, penthouse reduced for render2

## Judge / review summary

Review verdicts: Verdict: publishable. | Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000936 Meier and Frank Delivery Depot, Portland — manual review**

Verdict: publishable.
Sources: nomination Text read, Photos viewed.
Evidence: 1927 Half Modern, 4-story unpainted reinforced concrete, flat roof, whole block; rusticated incised base, dentil beltcourse, plain pilasters/capitals, plain frieze, steel multi-pane windows, 16 bays + end bays each elevation; S entrance center/surround/bronze letters, canopy west half, 4 roll-down garage doors (2 SE corner), W door north bay, penthouse + tank room.
Footprint 62.5×62.2 m ≈ 200 ft square ✓. Eave/frieze 17.2, penthouse 20.75 (Overture 20.5, floors 5 = 4 + penthouse).
Iterations: render1 massing/bays/base matched photo; canopy/entrance faint, penthouse oversize → canopy lightened/thickened, penthouse reduced. Render2 reads as photo.
Gaps: penthouse/tank positions inferred (not documented); lettering as band; muntin grid simplified.

### Independent review — iteration 3
Reviewer did not sculpt this model. Sources: cache Text read (Section 7), cache Photos viewed (pages 1-13 odd), render2 viewed; fixed largest discrepancies in `pipeline/manual/01000936.py`, reran with argument `3`, viewed render3.
Verdict: **publishable**.
Fixes: Pale built-up flat roof (was dark slab), concrete spandrel bands between upper floors, solid canopy slab on west half of Everett facade (photos 1/3/5).
Remaining: Penthouse/tank-room positions inferred; bronze lettering as band; muntin grid simplified.
Renders: render1, render2, render3.
