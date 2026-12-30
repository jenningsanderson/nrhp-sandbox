---
nrhp_ref: '93000015'
nrhp_refs_all:
- '93000015'
name: Francis, Clarence E., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 9717 SE. Cambridge Ln.
gers_id: 7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c
status: finished
publishable: true
held_reason: null
lon: -122.6502252
lat: 45.4519535
eave_height_m: 4.7
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000015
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
source_script: pipeline/manual/93000015.py
model_file: models/oregon/clackamas/models-by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c.gltf
index: models/oregon/clackamas/index.yaml
---

# 93000015 — Francis, Clarence E., House

9717 SE. Cambridge Ln., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Francis, Clarence E., House (93000015) — Milwaukie**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Tudor dark-red clinker brick, half-timbered stucco upper, many-gabled steep shake roof, leaded casements, U-plan, cast-stone doorway recessed porch, photos garden elevations; footprint 690m2 includes wings
- Model: 2 modelled floors, eave 6.4 m, total 12.3 m, gable roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c`, footprint area 690 m², queue height 5.879444599151611 m / floors None, match score 79.4 (medium), NRHP point distance 1.8 m
- Bespoke features: porch_front(b,FRONT,0.3,1.8,3.0,2); chimneys(b,2,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/93000015.py`, render1, render2, `models/oregon/by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c/model.gltf`, `models/oregon/by-gers/7cf67fd2-4679-47f7-9e0b-0c9a5e7adb3c/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: 1.5st Tudor massing lowered (EAVE 6.4->4.7, TOTAL 12.3->9.9) per Sec7/photo; many-gabled dormers added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
