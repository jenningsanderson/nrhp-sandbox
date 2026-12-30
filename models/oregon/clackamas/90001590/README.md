---
nrhp_ref: '90001590'
nrhp_refs_all:
- '90001590'
name: Clark, Elizabeth, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 812 John Adams St.
gers_id: 0d31292b-5f3b-4d30-abc8-c1f14e745a57
status: finished
publishable: true
held_reason: null
lon: -122.60298978461539
lat: 45.3567264
eave_height_m: 6.4
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001590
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
source_script: pipeline/manual/90001590.py
model_file: models/oregon/clackamas/models-by-gers/0d31292b-5f3b-4d30-abc8-c1f14e745a57.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60298978461539
  lat: 45.3567264
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000078e9cb7795a65ec0e954432cacad46409bbc129296a65ec01e4e603aadad464089096af896a65ec03177d267acad4640a736829e97a65ec0a7a73407adad46406ae7ea7d99a65ec009d68228a9ad4640416e75ef97a65ec01514ababa7ad4640e190b2ea98a65ec0bd5e5095a5ad46407d58141b98a65ec0b24005d1a4ad46402a464c3f97a65ec04656c8a6a6ad4640b85c589297a65ec0d46cd4f9a6ad4640ca0f012c97a65ec01542bdcfa7ad464089aaa97697a65ec0dae15410a8ad464078e9cb7795a65ec0e954432cacad4640
  bbox:
  - -122.6031184
  - 45.3565923
  - -122.6028728
  - 45.356849
  index_anchor_offset_m: 3.8
---

# 90001590 — Clark, Elizabeth, House

812 John Adams St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `0d31292b-5f3b-4d30-abc8-c1f14e745a57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Clark, Elizabeth, House (90001590) — Oregon City**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Georgian-modern red brick broadly pitched intersecting gable slate close eaves, W recessed entrance colossal moderne arch, N/S exterior chimneys N shed porch, garage wing, photos W/S
- Model: 2 modelled floors, eave 6.4 m, total 10.5 m, gable roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `0d31292b-5f3b-4d30-abc8-c1f14e745a57`, footprint area 224 m², queue height 6.4 m / floors None, match score 79.1 (medium), NRHP point distance 2.6 m
- Bespoke features: arch; porch_front(b,FRONT,0.34,1.7,3.4,2); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/90001590.py`, render1, render2, `models/oregon/by-gers/0d31292b-5f3b-4d30-abc8-c1f14e745a57/model.gltf`, `models/oregon/by-gers/0d31292b-5f3b-4d30-abc8-c1f14e745a57/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: colossal moderne entrance arch added, rectangular sash (arch=False), exterior chimneys enlarged per Sec7/W photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
