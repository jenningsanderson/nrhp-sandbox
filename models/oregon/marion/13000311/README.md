---
nrhp_ref: '13000311'
nrhp_refs_all:
- '13000311'
name: Hobson--Gehlen General Merchandise Store
state: oregon
county: Marion
county_slug: marion
city: Stayton
address: 189 N. 2nd Ave.
gers_id: 8e1afe2c-5c88-4812-959d-47157e1ef044
status: finished
publishable: true
held_reason: null
lon: -122.7936085
lat: 44.7964818
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000311
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000311.py
model_file: models/oregon/marion/models-by-gers/8e1afe2c-5c88-4812-959d-47157e1ef044.gltf
index: models/oregon/marion/index.yaml
---

# 13000311 — Hobson--Gehlen General Merchandise Store

189 N. 2nd Ave., Stayton, Marion County, Oregon.

Status **finished**. GERS `8e1afe2c-5c88-4812-959d-47157e1ef044`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000311.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Hobson--Gehlen General Merchandise Store (13000311) — Stayton**

- Verdict: **publishable**
- Source: Nomination Text PDF with embedded photos viewed (Photos PDF not digitized/placeholder)
- Evidence: 2st store 27x69ft front-gable E corrugated metal pent roof storefront brick chimney E peak, 1st rear W hip volume +S 1st garage shed false-front in footprint; photos embedded in Text PDF
- Model: 2 modelled floors, eave 6.8 m, total 10.9 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `8e1afe2c-5c88-4812-959d-47157e1ef044`, footprint area 383 m², queue height 4.061799049377441 m / floors None, match score 79.1 (medium), NRHP point distance 2.7 m
- Bespoke features: storefront; awning_front(b,FRONT,3.6,0.9,1.5); chimneys(b,1,TOTAL)
- Render1 → render2: Render1 gable axis wrong; ridge forced east-west toward east storefront gable.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/13000311.py`, render1, render2, `models/oregon/by-gers/8e1afe2c-5c88-4812-959d-47157e1ef044/model.gltf`, `models/oregon/by-gers/8e1afe2c-5c88-4812-959d-47157e1ef044/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side.
Largest discrepancy fix: pent roof over 3-bay storefront widened, side fenestration sparse, front-peak chimney per embedded photos/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
