---
nrhp_ref: '91001940'
nrhp_refs_all:
- '91001940'
name: Camp Four
state: montana
county: Big Horn
county_slug: big_horn
city: Fort Smith
address: 11 mi. NE of Fort Smith on Fort Smith--Hardin Co. Rd.
gers_id: b19c43ad-2a21-4699-bfd0-6a38e02b8555
status: finished
publishable: true
held_reason: null
lon: -107.89492346
lat: 45.413865439999995
eave_height_m: 3.73
total_height_m: 6.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001940
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Complex/identity: matched ML footprint is a single 15.4x9.3m rectangle; interpreted
    as the cookhouse (largest building, 6-window south dining elevation fits length) and modeled as L-plan
    dining+kitchen within that bbox plus small mudroom projections. The other 13 contributing buildings
    and water tank are not in this footprint/model. Identity inference not independently verified against
    compound l…'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001940.py
model_file: models/montana/big_horn/models-by-gers/b19c43ad-2a21-4699-bfd0-6a38e02b8555.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.89492346
  lat: 45.413865439999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a6d590b847f95ac050f7a68efab44640b8fb66ac47f95ac0f88903e8f7b446403c73c57b44f95ac051bb5f05f8b446402a4def8744f95ac0a92803acfab44640a6d590b847f95ac050f7a68efab44640
  bbox:
  - -107.8950025
  - 45.4138155
  - -107.8948049
  - 45.4138999
  index_anchor_offset_m: 1.77
---

# 91001940 — Camp Four

11 mi. NE of Fort Smith on Fort Smith--Hardin Co. Rd., Fort Smith, Big Horn County, Montana.

Status **finished**. GERS `b19c43ad-2a21-4699-bfd0-6a38e02b8555`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001940.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14 contributing buildings — 5 bunkhouses, a cook house, a shower, an office, 2 commissaries, a tool shed/workshop, an oil house, a root cellar and an outhouse
- The buildings are all of wood frame construction, single story, simply designed and painted white
- Cookhouse: The cookhouse, the largest building in the complex, is located at the north end of the compound
- The Lshaped massing is divided into a long dining room, with a kitchen across the rear
- main entrance accessing the dining room is located in a small mudroom which appears to have been an early addition to the west end
- A symmetrically spaced row of south-facing, double-hung, 2-over-2 windows illuminates the interior of the dining room

## Footprint mismatch

Complex/identity: matched ML footprint is a single 15.4x9.3m rectangle; interpreted as the cookhouse (largest building, 6-window south dining elevation fits length) and modeled as L-plan dining+kitchen within that bbox plus small mudroom projections. The other 13 contributing buildings and water tank are not in this footprint/model. Identity inference not independently verified against compound layout.

## Gaps

- Only cookhouse modeled; 13 other contributing buildings + water tank excluded (single matched footprint)
- Footprint identity as cookhouse inferred from size/elevation fit, not verified on compound plan
- Kitchen rear extent and north/west fenestration inferred; photos show south/east/west only
- Eave/ridge by photo proportion; Overture ML height 3.73m is neither
- Chimney material tone approximated with trim material (4-material palette)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
