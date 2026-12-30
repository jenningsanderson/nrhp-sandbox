---
nrhp_ref: '96001049'
nrhp_refs_all:
- '96001049'
name: Bank of Woodburn
state: oregon
county: Marion
county_slug: marion
city: Woodburn
address: 199 N. Front St.
gers_id: 76ffbb97-e8cf-44a4-95c7-f1f19c68d74d
status: finished
publishable: true
held_reason: null
lon: -122.857735
lat: 45.141750200000004
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001049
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
source_script: pipeline/manual/96001049.py
model_file: models/oregon/marion/models-by-gers/76ffbb97-e8cf-44a4-95c7-f1f19c68d74d.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.857735
  lat: 45.141750200000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000626a4b1de4b65ec095d4096822924640cd3ae3fbe2b65ec03b55be6724924640f56569a7e6b65ec098c11891289246408995d1c8e7b65ec0f240649126924640626a4b1de4b65ec095d4096822924640
  bbox:
  - -122.857897
  - 45.141675
  - -122.857604
  - 45.141863
  index_anchor_offset_m: 2.41
---

# 96001049 — Bank of Woodburn

199 N. Front St., Woodburn, Marion County, Oregon.

Status **finished**. GERS `76ffbb97-e8cf-44a4-95c7-f1f19c68d74d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001049.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Bank of Woodburn (96001049) — Woodburn**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Italianate brick/stucco E Front 21ft N Arthur 69ft diagonal NE main entry, decorative brick/stucco corner columns, arched upper windows, 20x20 lean-to, roof slopes W, photo exterior p45; footprint 196m2 vs text ~135m2 noted
- Model: 2 modelled floors, eave 7.8 m, total 8.6 m, flat roof, principal-facade azimuth 45°
- Root: Overture footprint/GERS `76ffbb97-e8cf-44a4-95c7-f1f19c68d74d`, footprint area 196 m², queue height 6.505950927734375 m / floors None, match score 79.1 (medium), NRHP point distance 2.4 m
- Bespoke features: arch; columns_front(b,FRONT,2,7.4,0.7,0.8)
- Render1 → render2: Render1 ground floor over-glazed as storefront; removed storefront, arched windows/door retained.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/96001049.py`, render1, render2, `models/oregon/by-gers/76ffbb97-e8cf-44a4-95c7-f1f19c68d74d/model.gltf`, `models/oregon/by-gers/76ffbb97-e8cf-44a4-95c7-f1f19c68d74d/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: diagonal NE corner entry arch + corner columns emphasized per Sec7/exterior photo p45. Regenerated bespoke script (no procedural generator), render3 saved: render3.
