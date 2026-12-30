---
nrhp_ref: '98001123'
nrhp_refs_all:
- '98001123'
name: Stellmacher, Gus and Emma, Farmstead
state: oregon
county: Linn
county_slug: linn
city: Tangent
address: 32404 Tangent Loop
gers_id: d4d0e1b9-150c-4311-b27d-73af58e62e38
status: finished
publishable: true
held_reason: null
lon: -123.0944535
lat: 44.5245674
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001123
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98001123.py
model_file: models/oregon/linn/models-by-gers/d4d0e1b9-150c-4311-b27d-73af58e62e38.gltf
index: models/oregon/linn/index.yaml
---

# 98001123 — Stellmacher, Gus and Emma, Farmstead

32404 Tangent Loop, Tangent, Linn County, Oregon.

Status **finished**. GERS `d4d0e1b9-150c-4311-b27d-73af58e62e38`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Stellmacher, Gus and Emma, Farmstead (98001123) — Tangent**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: Farmstead house only modelled: Queen Anne 2st three-sided bay imbricated shingle gables balustrade, wrap porch turned posts spindle frieze shed roof pediment chamfered corner, faces E Tangent Loop, barn/outbuildings separate not in footprint, photos E/historic
- Model: 2 modelled floors, eave 6.4 m, total 11.0 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `d4d0e1b9-150c-4311-b27d-73af58e62e38`, footprint area 215 m², queue height 4.368532180786133 m / floors None, match score 79.1 (medium), NRHP point distance 2.6 m
- Bespoke features: porch_front(b,FRONT,0.8,2.1,3.1,6); bay_front(b,FRONT,2,EAVE,0.7,2.8); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/98001123.py`, render1, render2, `models/oregon/by-gers/d4d0e1b9-150c-4311-b27d-73af58e62e38/model.gltf`, `models/oregon/by-gers/d4d0e1b9-150c-4311-b27d-73af58e62e38/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: three-sided parlor bay + wrap porch enlarged per Sec7/E facade. Regenerated bespoke script (no procedural generator), render3 saved: render3.
