---
nrhp_ref: '80003359'
nrhp_refs_all:
- '80003359'
name: Buehner, Philip, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5511 SE Hawthorne Blvd.
gers_id: 104a4567-1b14-4837-84b9-653088356322
status: finished
publishable: true
held_reason: null
lon: -122.60586771031774
lat: 45.51195105928827
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003359
  review: pipeline/manual-review/80003359-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)
    independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer);
    NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/80003359.py
model_file: models/oregon/multnomah/models-by-gers/104a4567-1b14-4837-84b9-653088356322.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.60581334000001
  lat: 45.51191716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000a0000003dc1b45ec2a65ec021db430c85c14640d8857a55c2a65ec00759bb9289c14640c043ac59c2a65ec0609e84888ac14640213020c5caa65ec001964b998ac146409ead28cacaa65ec09e865e3585c1464070bc96ebc8a65ec09e865e3585c14640525ed0e7c8a65ec0c2ecaf6884c1464037887bd1c3a65ec075f3435b84c14640c0266bd4c3a65ec0391d120885c146403dc1b45ec2a65ec021db430c85c14640
  bbox:
  - -122.6061273
  - 45.5118517
  - -122.6056112
  - 45.5120422
  index_anchor_offset_m: 5.66
---

# 80003359 — Buehner, Philip, House

5511 SE Hawthorne Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `104a4567-1b14-4837-84b9-653088356322`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003359.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- West lobe delineated; polygon N-S 21m vs 80ft/24.4m house, short
- Seminary east mass excluded

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer) independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review
