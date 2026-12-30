---
nrhp_ref: 08000472
nrhp_refs_all:
- 08000472
name: Wienecke, Emil and Ottilie, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 1325 NW. Federal St.
gers_id: 2590b6a2-012d-43e4-b849-96939b78baba
status: finished
publishable: true
held_reason: null
lon: -121.32518680000001
lat: 44.0614902
eave_height_m: 4.6
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000472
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
source_script: pipeline/manual/08000472.py
model_file: models/oregon/deschutes/models-by-gers/2590b6a2-012d-43e4-b849-96939b78baba.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.32518680000001
  lat: 44.0614902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000042959a3dd0545ec09f0436e7e0074640d0ed258dd1545ec0c442ad69de074640a88e554acf545ec0e98024ecdb0746401a36cafacd545ec0c442ad69de07464042959a3dd0545ec09f0436e7e0074640
  bbox:
  - -121.32529
  - 44.061399
  - -121.325072
  - 44.061551
  index_anchor_offset_m: 2.61
---

# 08000472 — Wienecke, Emil and Ottilie, House

1325 NW. Federal St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `2590b6a2-012d-43e4-b849-96939b78baba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000472.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Wienecke, Emil and Ottilie, House (08000472) — Bend**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 1.5st stucco rect 28x36ft longitudinal gable large flush side gable dormers cornice returns, SE front hip porch stucco columns parapet planters, 6/1 sash symmetrical, brick chimney, photo SE front
- Model: 2 modelled floors, eave 4.6 m, total 8.9 m, gable roof, principal-facade azimuth 135°
- Root: Overture footprint/GERS `2590b6a2-012d-43e4-b849-96939b78baba`, footprint area 147 m², queue height 3.6788108348846436 m / floors None, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: porch_front(b,FRONT,0.36,2.0,2.9,2); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 roof read pyramidal; ridge axis forced NE-SW longitudinal.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/08000472.py`, render1, render2, `models/oregon/by-gers/2590b6a2-012d-43e4-b849-96939b78baba/model.gltf`, `models/oregon/by-gers/2590b6a2-012d-43e4-b849-96939b78baba/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: SE hip porch enlarged, flush side-gable dormers emphasized per Sec7/SE photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
