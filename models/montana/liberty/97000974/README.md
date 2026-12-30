---
nrhp_ref: '97000974'
nrhp_refs_all:
- '97000974'
name: First Episcopal Methodist Church of Chester
state: montana
county: Liberty
county_slug: liberty
city: Chester
address: Jct. of Second St. and Madison
gers_id: 451c5ce3-c95a-4d07-b360-aef9163d4d26
status: finished
publishable: true
held_reason: null
lon: -110.96306790000001
lat: 48.51094528
eave_height_m: 4.35
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000974
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000974.py
model_file: models/montana/liberty/models-by-gers/451c5ce3-c95a-4d07-b360-aef9163d4d26.gltf
index: models/montana/liberty/index.yaml
anchor:
  lon: -110.96306790000001
  lat: 48.51094528
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 010300000001000000050000008a88ac7fa1bd5bc048eb5edd6741484070f2b62da5bd5bc09b5f83746741484094275a03a5bd5bc0a92d1ad764414840adbd4f55a1bd5bc055b9f53f654148408a88ac7fa1bd5bc048eb5edd67414840
  bbox:
  - -110.9632067
  - 48.5108899
  - -110.962972
  - 48.5109822
  index_anchor_offset_m: 16.71
---

# 97000974 — First Episcopal Methodist Church of Chester

Jct. of Second St. and Madison, Chester, Liberty County, Montana.

Status **finished**. GERS `451c5ce3-c95a-4d07-b360-aef9163d4d26`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000974.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Siding colour from B/W photo (dark) + museum use; lettering not modelled
- Bell tower louvres simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000974 First Episcopal Methodist Church of Chester — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Liberty (liberty)  Match: matched GERS 451c5ce3-c95a-4d07-b360-aef9163d4d26 assumptive=True tier B distanceM 9.2
Evidence: 451c5ce3 (9.2m, 148.2m2, 16.6x8.9m, named Liberty County Museum, museum place inside) accepted: nomination church is now Liberty County Museum (photo gable lettering), east front, long axis E-W; ad627638 (72m2) / bb15ec6e (156m2) / 38f29ff5 rejected: adjacent museum-complex/other buildings, no name/place inside; 370aa5c4 (283m2, First Episcopal Methodist Church place at edge) rejected: larger later church building east across Madison Ave, not the museum church

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000974.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000974.pdf (cache conflation/missoula-singles-churn/cache/97000974-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4, 'materials': 3, 'footprintFit': 4} mean 3.8. Footprint-fit <2.5 => held demote.

### Gaps
- Siding colour from B/W photo (dark) + museum use; lettering not modelled
- Bell tower louvres simplified

Result: finished models/montana/liberty/models-by-gers/451c5ce3-c95a-4d07-b360-aef9163d4d26.gltf bytes=62722 sha256=61fd2757fbbd36ffdd46db4879f8b8c306b9db48a7b475c560aa62fcca860d97
