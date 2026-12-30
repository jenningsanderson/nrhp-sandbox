---
nrhp_ref: 02000826
nrhp_refs_all:
- 02000826
name: Cobbs, Frank J. and Maude Louise, Estate
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2424 SW Montgomery Dr.
gers_id: 3197b544-630d-42c7-9452-cfa0bf01c2e0
status: finished
publishable: true
held_reason: null
lon: -122.7026574137931
lat: 45.5093783137931
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000826.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000826.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000826
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000826.py
model_file: models/oregon/multnomah/models-by-gers/3197b544-630d-42c7-9452-cfa0bf01c2e0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7026574137931
  lat: 45.5093783137931
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001d0000003c719417f4ac5ec0b1f8f2a732c14640e8723914f4ac5ec00894a87235c146400cea5be6f4ac5ec0d90f0c7b35c146408f6c53e1f4ac5ec0c06be1c336c146407c5aeac5f5ac5ec0a85725ec36c14640521dbcc0f6ac5ec014984eeb36c1464075abe7a4f7ac5ec05b8ccb0237c14640f2536694f8ac5ec0c6ccf40137c14640e59f747dfaac5ec0deb29eb536c1464003e7316ffaac5ec0a9d326f334c14640b5a272b8fbac5ec0c2bf081a33c146402cd3d457fcac5ec07b55c26e33c1464020b2ed59fcac5ec09f4b828131c1464067d47c95fcac5ec0b84bd18030c14640d2b8814cfcac5ec036035c902dc146406279a1cafaac5ec00c84ae8e2dc14640d9c3a8b5faac5ec0359bc76130c14640fdb6cc8ef9ac5ec04600811832c146405775fb51f9ac5ec00a44f41032c14640cea8f92af9ac5ec08dc6eb0b32c1464093793fc9f8ac5ec00aa0185932c146402d3e05c0f8ac5ec0b6fde19d32c14640d423b2b4f8ac5ec0b65906e632c146408772fd16f8ac5ec0f81a82e332c14640f3b5c24ff7ac5ec087a757ca32c14640fed6a94df7ac5ec0868db27e33c14640fa08a128f5ac5ec0338f577b33c1464023884e2af5ac5ec0877945a632c146403c719417f4ac5ec0b1f8f2a732c14640
  bbox:
  - -122.7029165
  - 45.5092028
  - -122.7023974
  - 45.5094913
  index_anchor_offset_m: 11.58
---

# 02000826 — Cobbs, Frank J. and Maude Louise, Estate

2424 SW Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3197b544-630d-42c7-9452-cfa0bf01c2e0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000826.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000826 — Cobbs, Frank J. and Maude Louise, Estate (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Jacobethan estate: brick English bond main house stone trim, stucco/half-timber telescoping wings+garage wing, gray slate gable roof, fluted chimneys, oriel, leaded casements, Tudor arched entrance; photo estate from drive

Model: bespoke `pipeline/manual/02000826.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 592 m2, GERS `3197b544-630d-42c7-9452-cfa0bf01c2e0`).
Eave 6.4 m, total 9.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: sprawling wing footprint correct but openings sparse/arch trim washed; bay spacing tightened, dormers raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/02000826.py`; packet `models/oregon/by-gers/3197b544-630d-42c7-9452-cfa0bf01c2e0/model.gltf` +
`metadata.json` (389976 bytes, sha256 0a6252596213…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: single fan roof erased telescoping wings, conical turret, oriel entrance porch and loggia; turret, gabled oriel porch, arched loggia front and fluted chimneys added, slate roof.

Regenerated from bespoke `pipeline/manual/02000826.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
