---
nrhp_ref: '90000282'
nrhp_refs_all:
- '90000282'
name: Voorhies, Amos E., House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 421 NW. B St.
gers_id: d2ef80b2-09de-4aa9-857b-0cbb70f05779
status: finished
publishable: true
held_reason: null
lon: -123.32965286000001
lat: 42.44419286
eave_height_m: 6.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000282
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
source_script: pipeline/manual/90000282.py
model_file: models/oregon/josephine/models-by-gers/d2ef80b2-09de-4aa9-857b-0cbb70f05779.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32965286000001
  lat: 42.44419286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000064f668601ad55ec0900d49d2da38454059260d7f17d55ec08b6ab697d9384540ad83280417d55ec001f1040cdc384540b75384e519d55ec006949746dd38454064f668601ad55ec0900d49d2da384540
  bbox:
  - -123.3297349
  - 42.4441404
  - -123.3295298
  - 42.4442528
  index_anchor_offset_m: 1.74
---

# 90000282 — Voorhies, Amos E., House

421 NW. B St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `d2ef80b2-09de-4aa9-857b-0cbb70f05779`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000282.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Voorhies, Amos E., House (90000282) — Grants Pass**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Colonial Cape Cod gable 36x25ft main faces N, wide weatherboard boxed cornice returns, broken-pediment door engaged columns, 6/6 sash shutters, sunporch, photo N front
- Model: 2 modelled floors, eave 6.2 m, total 10.0 m, gable roof, principal-facade azimuth 0°
- Root: Overture footprint/GERS `d2ef80b2-09de-4aa9-857b-0cbb70f05779`, footprint area 130 m², queue height 5.562149524688721 m / floors None, match score 79.5 (medium), NRHP point distance 1.5 m
- Bespoke features: columns_front(b,FRONT,2,2.9,1.1,0.24); pediment_front(b,FRONT,2.9,3.7,0.26,1.0); chimneys(b,2,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
- Render1 → render2: Render1 dormers floated white on roof slope; removed, pedimented entry/chimneys retained.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/90000282.py`, render1, render2, `models/oregon/by-gers/d2ef80b2-09de-4aa9-857b-0cbb70f05779/model.gltf`, `models/oregon/by-gers/d2ef80b2-09de-4aa9-857b-0cbb70f05779/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: Cape Cod roof lowered (TOTAL 10.0->8.7), 5-bay symmetrical facade and broken-pediment door enlarged per Sec7/N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
