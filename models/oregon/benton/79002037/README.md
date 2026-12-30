---
nrhp_ref: '79002037'
nrhp_refs_all:
- '79002037'
name: Caton, Jesse H., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 602 NW 4th St.
gers_id: dca1a881-5e74-4c17-978b-0c3e35b99bae
status: finished
publishable: true
held_reason: null
lon: -123.2595574
lat: 44.5698757
eave_height_m: 6.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002037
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
source_script: pipeline/manual/79002037.py
model_file: models/oregon/benton/models-by-gers/dca1a881-5e74-4c17-978b-0c3e35b99bae.gltf
index: models/oregon/benton/index.yaml
---

# 79002037 — Caton, Jesse H., House

602 NW 4th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `dca1a881-5e74-4c17-978b-0c3e35b99bae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Caton, Jesse H., House (79002037) — Corvallis**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: Greek Revival T-plan 2st entrance/gable E 4th St, 1st service wing, porch/living/dining/kitchen additions carriage house connected, green siding white trim shake roof entablature, photos blurry E/S; footprint incl additions
- Model: 2 modelled floors, eave 6.2 m, total 10.0 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `dca1a881-5e74-4c17-978b-0c3e35b99bae`, footprint area 300 m², queue height 4.4204583168029785 m / floors None, match score 79.1 (medium), NRHP point distance 2.5 m
- Bespoke features: porch_front(b,FRONT,0.6,2.0,3.0,4); chimneys(b,1,TOTAL); dormers_front(b,FRONT,1,EAVE,TOTAL)
- Render1 → render2: Render1 roof read as shed; ridge forced east-west toward east entrance gable.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/79002037.py`, render1, render2, `models/oregon/by-gers/dca1a881-5e74-4c17-978b-0c3e35b99bae/model.gltf`, `models/oregon/by-gers/dca1a881-5e74-4c17-978b-0c3e35b99bae/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: T-plan gable steepened, entrance porch enlarged per Sec7/blurry E photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
