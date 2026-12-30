---
nrhp_ref: 00000449
nrhp_refs_all:
- 00000449
name: Villa St. Clara Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 909 SW Twelfth Ave.
gers_id: bd89aae8-1665-4aad-b929-1fa0135ce572
status: finished
publishable: true
held_reason: null
lon: -122.6852607125
lat: 45.5191316625
eave_height_m: 19.5
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000449
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/00000449.py
model_file: models/oregon/multnomah/models-by-gers/bd89aae8-1665-4aad-b929-1fa0135ce572.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6852607125
  lat: 45.5191316625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000001ae6badfd7ab5ec05fe8b6e974c2464072924149dcab5ec0bdfe243e77c24640e2a6abe0dcab5ec07758970975c246400cc79860ddab5ec0d105f52d73c2464006973380dcab5ec0d780adb772c2464047c8409eddab5ec07a14538e6ec24640c0ab8a15daab5ec0ab4203b16cc246401ae6badfd7ab5ec05fe8b6e974c24640
  bbox:
  - -122.6854015
  - 45.518942
  - -122.6850509
  - 45.519264
  index_anchor_offset_m: 7.76
---

# 00000449 — Villa St. Clara Apartments

909 SW Twelfth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `bd89aae8-1665-4aad-b929-1fa0135ce572`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000449.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Villa St. Clara Apartments (00000449) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 5st+daylight basement Italian Renaissance L-plan 96x70.8ft, rusticated base brick shaft buff-to-burnt-orange, deep pressed-metal cornice modillions dentils, corner 12th/Taylor, photos E/S
- Model: 6 modelled floors, eave 19.5 m, total 20.6 m, flat roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `bd89aae8-1665-4aad-b929-1fa0135ce572`, footprint area 602 m², queue height 23.1 m / floors 6, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: band(b,0,3.4,'stone',0.16); band(b,18.6,19.5,'trim',0.22); awning_front(b,FRONT,3.8,0.28,1.6)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/00000449.py`, render1, render2, `models/oregon/by-gers/bd89aae8-1665-4aad-b929-1fa0135ce572/model.gltf`, `models/oregon/by-gers/bd89aae8-1665-4aad-b929-1fa0135ce572/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: paired window rhythm + deep cornice band + entrance canopy enlarged per Sec7/E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
