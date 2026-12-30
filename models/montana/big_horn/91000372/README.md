---
nrhp_ref: '91000372'
nrhp_refs_all:
- '91000372'
name: Sullivan Rooming House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 217 W. Sixth St.
gers_id: f4c610a6-cb3e-4819-8491-2ec6257b1754
status: finished
publishable: true
held_reason: null
lon: -107.60992664
lat: 45.7345502
eave_height_m: 3.45
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000372
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000372.py
model_file: models/montana/big_horn/models-by-gers/f4c610a6-cb3e-4819-8491-2ec6257b1754.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60992664
  lat: 45.7345502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000e4fb3d0c08e75ac038143e5b07de46406cd674980ae75ac0f01fc14307de4640a15f00860ae75ac0f217c45103de46401a85c9f907e75ac0a54c6a6803de4640e4fb3d0c08e75ac038143e5b07de4640
  bbox:
  - -107.6100217
  - 45.7344763
  - -107.6098618
  - 45.7345995
  index_anchor_offset_m: 16.44
---

# 91000372 — Sullivan Rooming House

217 W. Sixth St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `f4c610a6-cb3e-4819-8491-2ec6257b1754`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000372.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stucco garage E rear contributing separate footprint not modeled
- Screen porch mullion rhythm simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000372 Sullivan Rooming House — REVIEW (Big Horn churn 2026-12-28)**

Match: matched GERS f4c610a6-cb3e-4819-8491-2ec6257b1754 assumptive=True tier B distanceM 8.71
Evidence: Nearest 4b83757f (5.84m, also Boyum nearest) rejected: contains 611 North Cody Avenue; duplicate claim resolved by address; d681b6f1 (8.70m, 51.7m2) rejected: garage-scale, no 217 address; Reassigned f4c610a6 (8.71m): contains exact address 217 6th Street West; 12.2x13.5m rectangle

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000372.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000372.pdf (cache conflation/big-horn-churn/cache/91000372-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 S dormer buried slits, porch screen hidden, E gable upper windows inside wall
- render2 dormer proud/taller, porch proud, gable windows proud, ridge lowered
- render3 JUDGE same-agent: N dormer lowered (tower above ridge), porch mullions widened

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 4} mean 3.6. Footprint-fit >=2.5 required to publish; jail held at 1.

### Gaps
- Stucco garage E rear contributing separate footprint not modeled
- Screen porch mullion rhythm simplified

Result: finished models/montana/big_horn/models-by-gers/f4c610a6-cb3e-4819-8491-2ec6257b1754.gltf bytes=89014 sha256=7429dc58e811a16b53c5fee6bd3346c87dc9ab2959eca9866d3045c60620635a

### Independent critical judge (separate agent, did not sculpt) — 2026-12-28
Re-read Section 7 (cache conflation/big-horn-churn/cache/91000372-Text.pdf), re-viewed nomination photo page(s) vs render3, checked footprint/candidates in phase1.json.
Scores /5 (post-fix): {'massingRoof': 3.5, 'openingsBays': 4.0, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.60. Footprint-fit 3.5 (>=2.5, publishable; demote only if <2.5).
Largest discrepancy: S gable dormer peak 6.9m above main ridge 6.6m (photo peak below ridge), N dormer near-ridge tower, S front only one paired window group vs photo two.
Fix: S dormer z1 6.0->5.5 (peak 6.4), N dormer z1 5.35->5.15 (peak 6.05), two paired S window groups E of porch. Render: render4 (render3 pre-existed as sculptor same-agent judge, so independent iteration is render4; iterations=4).
Result: finished models/montana/big_horn/models-by-gers/f4c610a6-cb3e-4819-8491-2ec6257b1754.gltf bytes=93760 sha256=d8d4c276343f2825990e8d5852ca61f9bf289cd15dd50c5770fd48738be4b279 reviewer=independent (also in glTF node extras).
