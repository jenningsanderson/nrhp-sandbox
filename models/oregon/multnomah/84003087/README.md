---
nrhp_ref: '84003087'
nrhp_refs_all:
- '84003087'
name: New Heathman Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 712 SW Salmon St.
gers_id: 500993a0-a62a-417d-9e4f-fdcb2bbf5d9d
status: finished
publishable: true
held_reason: null
lon: -122.68114226666665
lat: 45.51715594444445
eave_height_m: 31.0
total_height_m: 32.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003087
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003087.py
model_file: models/oregon/multnomah/models-by-gers/500993a0-a62a-417d-9e4f-fdcb2bbf5d9d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68114226666665
  lat: 45.51715594444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f66c0cf093ab5ec0379c436337c2464094b1eb2898ab5ec0a1bc8fa339c24640f95cb75299ab5ec0c19f2b5b35c24640f2f2cf679bab5ec0d1f533ab2dc2464081994a9a9aab5ec03cac263e2dc24640f88491039bab5ec0a2ed98ba2bc2464095f9a29897ab5ec062d630e829c246405b608f8994ab5ec0c776082d35c24640f66c0cf093ab5ec0379c436337c24640
  bbox:
  - -122.6813602
  - 45.5169039
  - -122.6809044
  - 45.517384
  index_anchor_offset_m: 2.59
---

# 84003087 — New Heathman Hotel

712 SW Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `500993a0-a62a-417d-9e4f-fdcb2bbf5d9d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Diaper diamonds rendered as dark top-story field (pattern not modelled per-brick); roof sign omitted; S/W painted-concrete distinction noted not colour-split per edge
- Footprint plan irregular/rotated vs text rectangle; modelled footprint-rooted as-is

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003087 New Heathman Hotel (Portland) — REVIEW**

Status: **publishable**

Evidence: Nomination Text read (Sec.7), Photos PDF rendered and viewed (aerial + street). 1927, 10-story RC, light combed brick N+E, 160x70ft, flat roof, diamond-diaper top story, cast-stone quoins, wide panels at 2nd/10th floors, corbel cornice, N 7 bays / E (Broadway) 13 bays, angled Salmon entrance, Broadway retail with awnings.

Iteration: Render1 quoins read as white studs, penthouse oversized, S/W faces blank; quoins made flush, penthouse reduced, south/west window rows added. Render2 viewed: regular 10-story grid, diaper top band, storefronts/awnings match photo massing.

Gaps/held: Diaper pattern rendered as dark top-story field, not per-brick diamonds; roof sign omitted; S/W painted-concrete distinction not colour-split per edge; footprint irregular/rotated vs text rectangle, modelled as-is.

Script: `pipeline/manual/84003087.py` · Renders: render1, render2

Independent review (iteration 3): Reviewer did not sculpt; cache Text re-read, Photos viewed, render2/script/metadata checked. Fix: Chamfer (Salmon/Broadway corner) upper windows added — was blank 8m face; diaper top story lightened to stone field with dark diamond accents E+N; render3 viewed — corner grid and light diaper band match aerial photo better.

Verdict: **publishable**.

Renders: render3 (added)
