---
nrhp_ref: '93000013'
nrhp_refs_all:
- '93000013'
name: Feldman, Adam and Johanna, House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 8808 SW. Rambler Ln.
gers_id: 15ad9dbe-67ea-49a7-b7bf-b0973923eadb
status: finished
publishable: true
held_reason: null
lon: -122.76762203000001
lat: 45.46691478
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000013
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
source_script: pipeline/manual/93000013.py
model_file: models/oregon/washington/models-by-gers/15ad9dbe-67ea-49a7-b7bf-b0973923eadb.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.76762203000001
  lat: 45.46691478
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000140000002b5899df1fb15ec083a9c18fc5bb4640b4aed17220b15ec0592a148ec5bb46409c6c037720b15ec0e8f86871c6bb46407e22aa4b21b15ec029bae46ec6bb4640cb040d4721b15ec089aeb085c5bb464078a7f1c121b15ec05f2f0384c5bb46405a492bbe21b15ec089c855d1c4bb4640d7f445e721b15ec089c855d1c4bb464078d503e621b15ec0cc33e5f9c2bb46409b21b0cd21b15ec01a33897ac1bb46406c2ae67b21b15ec0aff25f7bc1bb46400d0ba47a21b15ec06ed5bf35c1bb464043f68b2320b15ec0eb52c83ac1bb4640d8b5622420b15ec0c7342e77c1bb4640a2a2a0ca1fb15ec05cf40478c1bb4640d84235ca1fb15ec061f3bbfac2bb46402b137ea91fb15ec08a7269fcc2bb46405bae23b31fb15ec02ac01ce2c4bb4640d8593edc1fb15ec02ac01ce2c4bb46402b5899df1fb15ec083a9c18fc5bb4640
  bbox:
  - -122.7676943
  - 45.4668338
  - -122.7675575
  - 45.4669935
  index_anchor_offset_m: 0.37
---

# 93000013 — Feldman, Adam and Johanna, House

8808 SW. Rambler Ln., Portland, Washington County, Oregon.

Status **finished**. GERS `15ad9dbe-67ea-49a7-b7bf-b0973923eadb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000013.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000013 — Feldman, Adam and Johanna, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Rural Gothic T-plan weatherboard gable roofs, gabled projections 3 elevations fancy ornament pointed-arch paired windows, polygonal bays S/W, SE front porch spindlework; photo east front

Model: bespoke `pipeline/manual/93000013.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 156 m2, GERS `15ad9dbe-67ea-49a7-b7bf-b0973923eadb`).
Eave 6.2 m, total 9.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: east front bays sparse vs paired pointed-arch windows; spacing tightened. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93000013.py`; packet `models/oregon/by-gers/15ad9dbe-67ea-49a7-b7bf-b0973923eadb/model.gltf` +
`metadata.json` (147520 bytes, sha256 4959a6e2e124…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: fancy front gable ornament, spindle porch and polygonal bays missing and walls too dark; front gablet, columned porch, bays and lighter weatherboard added.

Regenerated from bespoke `pipeline/manual/93000013.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
