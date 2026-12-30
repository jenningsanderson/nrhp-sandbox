---
nrhp_ref: '11000701'
nrhp_refs_all:
- '11000701'
name: Carlton Community Church
state: montana
county: Missoula
county_slug: missoula
city: Florence
address: 20075 Old MT 93
gers_id: fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d
status: finished
publishable: true
held_reason: null
lon: -114.07970076099997
lat: 46.680601540000055
eave_height_m: 3.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000701
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/11000701.py
model_file: models/montana/missoula/models-by-gers/fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d.gltf
index: models/montana/missoula/index.yaml
---

# 11000701 — Carlton Community Church

20075 Old MT 93, Florence, Missoula County, Montana.

Status **finished**. GERS `fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000701.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint 20.7x4.7m narrower than nominal 52x24ft church; labelled
- Photos PDF not digitized; Text PDF exterior photos pp23-24 used as substitute
- Stained-glass lancets simplified, no photo textures

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000701 Carlton Community Church — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Missoula (missoula)  Match: matched GERS fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d assumptive=True tier B distanceM 16.57
Evidence: Nearest fb6fbb0b (16.6m, 98.7m2, 20.7x4.7m rotated rectangle, ML h5.81) accepted assumptive: contains 19827 Old Highway 93 South; long axis ENE = 52x24ft church (15.8x7.3m, ML footprint narrower/shrunk, area 98.7 vs 116m2 nominal); 2c7a9b5c (314.6m, 853.9m2, named Florence-Carlton Community Church, contains listed 20075 Old Highway 93) rejected: the 1980s NEW church south of historic church per Section 7, not the historic building; Other candidates 89m+ are Sun Valley Rd houses, no church form/address

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000701.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000701.pdf (cache conflation/missoula-singles-churn/cache/11000701-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 4, 'materials': 4, 'footprintFit': 3} mean 3.8. Footprint-fit <2.5 => held demote.

### Gaps
- ML footprint 20.7x4.7m narrower than nominal 52x24ft church; labelled
- Photos PDF not digitized; Text PDF exterior photos pp23-24 used as substitute
- Stained-glass lancets simplified, no photo textures

Result: finished models/montana/missoula/models-by-gers/fb6fbb0b-276e-4a06-b509-dfbbcbe8df1d.gltf bytes=47706 sha256=6c05bea96c5874dfa154057994a3b1dd453f77b8aed280ba3fc2b3ca58084e24
