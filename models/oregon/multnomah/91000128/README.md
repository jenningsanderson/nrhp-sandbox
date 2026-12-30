---
nrhp_ref: '91000128'
nrhp_refs_all:
- '91000128'
name: Edwards, J. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2645 SW. Alta Vista Pl.
gers_id: 7f96717e-8775-46e4-bdab-4e82a10bbee7
status: finished
publishable: true
held_reason: null
lon: -122.70467995294118
lat: 45.50882417647058
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000128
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
source_script: pipeline/manual/91000128.py
model_file: models/oregon/multnomah/models-by-gers/7f96717e-8775-46e4-bdab-4e82a10bbee7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70467995294118
  lat: 45.50882417647058
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000004e22670616ad5ec0958c52f822c14640adfc8dd115ad5ec029bcba1924c14640cfc364051aad5ec0edcbe37a25c14640ed9458631aad5ec0c46c133823c14640c371cfa91aad5ec0e2e1e24d23c146409f6a3ef81aad5ec0b90c497721c146409e7eabd01bad5ec0a9ef46301fc14640bc4f9f2e1cad5ec03ddd2f551fc1464015223bca1cad5ec0dfac1cb51dc14640b66455841bad5ec0d965aec21cc146402e84e6841aad5ec01a91836d1fc14640b1d8cb5b1aad5ec037d8405f1fc1464052184adc19ad5ec0a8e90ebd20c146400b3bd6d619ad5ec05419c6dd20c1464012f0106b16ad5ec07f28e2be1fc14640e3b32be315ad5ec01e1439e922c146404e22670616ad5ec0958c52f822c14640
  bbox:
  - -122.7048822
  - 45.5086902
  - -122.7044567
  - 45.5089563
  index_anchor_offset_m: 4.03
---

# 91000128 — Edwards, J. G., House

2645 SW. Alta Vista Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7f96717e-8775-46e4-bdab-4e82a10bbee7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000128 — Edwards, J. G., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Norman Farmhouse angled L stucco over hollow tile, Welsh slate intersecting gables, arched doorways, half-timber bays, prominent brick chimneys, south front turnaround; photo historic looking west

Model: bespoke `pipeline/manual/91000128.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 418 m2, GERS `7f96717e-8775-46e4-bdab-4e82a10bbee7`).
Eave 6.4 m, total 10.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: slate gables shallow and brown trim read as boarded windows; ridge raised, trim lightened. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000128.py`; packet `models/oregon/by-gers/7f96717e-8775-46e4-bdab-4e82a10bbee7/model.gltf` +
`metadata.json` (339487 bytes, sha256 8cf622261c6d…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: intersecting slate gables, prominent brick chimneys and arched doorway missing under fan roof; front/side gablets, arched entry, half-timber bays and enlarged chimneys added.

Regenerated from bespoke `pipeline/manual/91000128.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
