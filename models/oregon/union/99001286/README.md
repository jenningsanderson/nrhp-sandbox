---
nrhp_ref: '99001286'
nrhp_refs_all:
- '99001286'
name: Hudelson, A.B. and Son, Building
state: oregon
county: Union
county_slug: union
city: North Powder
address: 200 E St.
gers_id: a7b3f641-9b67-4a08-8569-456b7f498414
status: finished
publishable: true
held_reason: null
lon: -117.91972222
lat: 45.0286308
eave_height_m: 4.3
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001286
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
source_script: pipeline/manual/99001286.py
model_file: models/oregon/union/models-by-gers/a7b3f641-9b67-4a08-8569-456b7f498414.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.91972222
  lat: 45.0286308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d8bcaab3da7a5dc01a694e03ab83464042846ee5db7a5dc06614cb2dad8346407615f7c4df7a5dc003756feaa88346400b4e3393de7a5dc0b7c9f2bfa6834640d8bcaab3da7a5dc01a694e03ab834640
  bbox:
  - -117.9199078
  - 45.0285263
  - -117.9195985
  - 45.0287225
  index_anchor_offset_m: 2.54
---

# 99001286 — Hudelson, A.B. and Son, Building

200 E St., North Powder, Union County, Oregon.

Status **finished**. GERS `a7b3f641-9b67-4a08-8569-456b7f498414`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001286.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Hudelson, A.B. and Son, Building (99001286) — North Powder**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 1st stone 28x80ft wall13'11 ridge+8'4 front crest+3'2 total25'6, W front 1900 crest display windows stone arches rusticated imposts, photos W/S
- Model: 1 modelled floors, eave 4.3 m, total 9.4 m, gable roof, principal-facade azimuth 270°
- Root: Overture footprint/GERS `a7b3f641-9b67-4a08-8569-456b7f498414`, footprint area 221 m², queue height 4.451424598693848 m / floors None, match score 79.1 (medium), NRHP point distance 2.7 m
- Bespoke features: storefront; arch; pediment_front(b,FRONT,5.6,7.8,0.55,0.5); crests(b,FRONT,5.4,5)
- Render1 → render2: Render1 put storefront/pediment on long side; front-edge selection changed to closest-azimuth so west short front carries crest/pediment.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/99001286.py`, render1, render2, `models/oregon/by-gers/a7b3f641-9b67-4a08-8569-456b7f498414/model.gltf`, `models/oregon/by-gers/a7b3f641-9b67-4a08-8569-456b7f498414/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: stone front crest/pediment enlarged to 25ft6 total, side arched openings sparse per Sec7/W photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
