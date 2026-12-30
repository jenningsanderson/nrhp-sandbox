---
nrhp_ref: '83002173'
nrhp_refs_all:
- '83002173'
name: Lytle, Robert F., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1914 NE 22nd Ave.
gers_id: 2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610
status: finished
publishable: true
held_reason: null
lon: -122.64262979565217
lat: 45.536727247826086
eave_height_m: 8.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002173
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/83002173.py
model_file: models/oregon/multnomah/models-by-gers/2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64262979565217
  lat: 45.536727247826086
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001700000029a84d4123a95ec0d9887148b4c4464035c9343f23a95ec0f246414bb2c44640002c3c7922a95ec01cc6ee4cb2c44640778d4c7622a95ec03b2d89fdafc446402a66ce4422a95ec0d0ec5ffeafc4464095a6f74322a95ec0886eac7aafc44640613d491520a95ec005ecb47fafc446402b9db41520a95ec08e2be400b0c44640f09b0cd81fa95ec023ebba01b0c44640d8593edc1fa95ec0e6da06a4b3c44640f65be0971fa95ec07a9adda4b3c44640debded531fa95ec0f16e1bfcb3c446403ddd2f551fa95ec0c1a2c794b4c4464025f785a11fa95ec0ebabab02b5c44640e47a25da1fa95ec0ebabab02b5c44640aeda90da1fa95ec0eb07d04ab5c446401a074d011fa95ec014877d4cb5c4464079268f021fa95ec0de9b95a3b6c44640d2263dc21fa95ec0b41ce8a1b6c446409c86a8c21fa95ec0c6b5ebefb6c446401eb814a122a95ec01fb935e9b6c446409519259e22a95ec003081f4ab4c4464029a84d4123a95ec0d9887148b4c44640
  bbox:
  - -122.6427768
  - 45.5366052
  - -122.6425174
  - 45.5368328
  index_anchor_offset_m: 3.77
---

# 83002173 — Lytle, Robert F., House

1914 NE 22nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002173.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002173 — Lytle, Robert F., House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Mediterranean Colonial stucco red tile hip colossal Ionic portico loggia dormer chimney
Model: eave 8.2m total 10.8m roof hip, rooted in Overture footprint/GERS 2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610, features portico6,dorm1,chim1,balustrade.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/83002173.py; models/oregon/by-gers/2c5ffd1a-ac2c-49fd-8a0c-854e0dbe0610/model.gltf + metadata.json; renders render1, render2, render3
