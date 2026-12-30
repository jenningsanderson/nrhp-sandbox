---
nrhp_ref: '91000371'
nrhp_refs_all:
- '91000371'
name: Boyum, John, House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 225 W. Sixth St.
gers_id: 99c568ec-4dae-4231-bddb-1938cbab10ca
status: finished
publishable: true
held_reason: null
lon: -107.61020937142858
lat: 45.73454661428571
eave_height_m: 3.3
total_height_m: 6.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000371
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
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000371.py
model_file: models/montana/big_horn/models-by-gers/99c568ec-4dae-4231-bddb-1938cbab10ca.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.61020937142858
  lat: 45.73454661428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 01030000000100000007000000104e55eb0ee75ac0af0221fe06de464099034e000fe75ac075c8cd7003de4640c4d0eae40ce75ac099147a5803de464017b83cd60ce75ac08613e2db05de4640ca79b5920ce75ac0331587d805de4640eedc6a8c0ce75ac0141049e306de4640104e55eb0ee75ac0af0221fe06de4640
  bbox:
  - -107.6102906
  - 45.7344771
  - -107.6101409
  - 45.7345884
  index_anchor_offset_m: 15.18
---

# 91000371 — Boyum, John, House

225 W. Sixth St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `99c568ec-4dae-4231-bddb-1938cbab10ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000371.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage E rear contributing separate footprint not modeled
- Shingle/clapboard bands simplified, colours from B/W photo + text only
- NE footprint notch is ML geometry, roof prism covers it

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000371 Boyum, John, House — REVIEW (Big Horn churn 2026-12-28)**

Match: matched GERS 99c568ec-4dae-4231-bddb-1938cbab10ca assumptive=True tier B distanceM 8.88
Evidence: Nearest 4b83757f-c202-4bc7-bd59-7c25961a4192 (8.03m) rejected: contains exact address 611 North Cody Avenue, not 225 W Sixth; Reassigned 99c568ec (8.88m): contains exact address 225 6th Street West; square 12.0x12.7m footprint matches square Craftsman massing

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000371.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000371.pdf (cache conflation/big-horn-churn/cache/91000371-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 az35 SE view, roof too steep, S dormer windows slits buried in slope, porch screen solid
- render2 az305 SW photo view, ridge lowered, dormers proud/taller, screen mullions added (invisible: <0.2m boxes skipped by walls())
- render3 JUDGE same-agent: mullions widened >=0.2m, dormer centre divider for two pairs

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 4, 'materials': 3.5, 'footprintFit': 4} mean 3.7. Footprint-fit >=2.5 required to publish; jail held at 1.

### Gaps
- Garage E rear contributing separate footprint not modeled
- Shingle/clapboard bands simplified, colours from B/W photo + text only
- NE footprint notch is ML geometry, roof prism covers it

Result: finished models/montana/big_horn/models-by-gers/99c568ec-4dae-4231-bddb-1938cbab10ca.gltf bytes=97104 sha256=0f45735da8cfa0b4351f471d6ec752fb486824486db185b724b45cd336383ad7

### Independent critical judge (separate agent, did not sculpt) — 2026-12-28
Re-read Section 7 (cache conflation/big-horn-churn/cache/91000371-Text.pdf), re-viewed nomination photo page(s) vs render3, checked footprint/candidates in phase1.json.
Scores /5 (post-fix): {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3.5} mean 3.50. Footprint-fit 3.5 (>=2.5, publishable; demote only if <2.5).
Largest discrepancy: S shed dormer 7.0m (~60% of S facade) vs photo ~45%, upper shingle story missing (thin band only), porch screen rendered as 11 white colonnade stripes.
Fix: dormer narrowed to 5.0m centred x0.2 with pair divider, shingle band extended 2.55m->eave, porch posts reduced to 4 pale posts/5 dark screen panels. Render: render4 (render3 pre-existed as sculptor same-agent judge, so independent iteration is render4; iterations=4).
Result: finished models/montana/big_horn/models-by-gers/99c568ec-4dae-4231-bddb-1938cbab10ca.gltf bytes=85144 sha256=634e69f9b12896749fc59646616c4fd1ed519cea8cd5bb5bddfd1fb9a98cc469 reviewer=independent (also in glTF node extras).
