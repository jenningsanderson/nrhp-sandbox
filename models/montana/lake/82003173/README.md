---
nrhp_ref: '82003173'
nrhp_refs_all:
- '82003173'
name: Fort Connah Site
state: montana
county: Lake
county_slug: lake
city: Post Creek
address: US 93
gers_id: f335be51-a1d9-4cfd-a0c6-c22a6251e647
status: finished
publishable: true
held_reason: null
lon: -114.08799514
lat: 47.40560458
eave_height_m: 2.45
total_height_m: 4.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003173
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
source_script: pipeline/manual/82003173.py
model_file: models/montana/lake/models-by-gers/f335be51-a1d9-4cfd-a0c6-c22a6251e647.gltf
index: models/montana/lake/index.yaml
anchor:
  lon: -114.08799514
  lat: 47.40560458
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/missoula-singles-churn/phase1.json
  footprint_wkb_hex: 010300000001000000050000003dee00f4a0855cc0b7f3588eebb347404291932ea2855cc058a3682fecb34740a79b1fdaa2855cc0ee540acbe9b34740d798219fa1855cc04da5fa29e9b347403dee00f4a0855cc0b7f3588eebb34740
  bbox:
  - -114.0880647
  - 47.4055531
  - -114.0879488
  - 47.4056453
  index_anchor_offset_m: 15.9
---

# 82003173 — Fort Connah Site

US 93, Post Creek, Lake County, Montana.

Status **finished**. GERS `f335be51-a1d9-4cfd-a0c6-c22a6251e647`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003173.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- ML footprint 8.6x6.0m oversize vs nominal 24x16ft; labelled
- Gravesite parcel not modeled
- Log channelling as course bands

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003173 Fort Connah Site — REVIEW (Missoula+singles churn B 2026-12-28)**

County: Lake (lake)  Match: matched GERS f335be51-a1d9-4cfd-a0c6-c22a6251e647 assumptive=True tier B distanceM 10.73
Evidence: Only 2 buildings in 1km envelope: f335be51 (10.7m, 52.6m2, 8.6x6.0m ML, contains 71450 US Highway 93) accepted assumptive vs ced42b65 (17.0m, 43.4m2) 12m south - duplicate/offset ML trace of same sole surviving building; f335 nearer NRHP point + address inside; Both oversize vs 24x16ft (7.3x4.9m, 35.7m2); ML roof overhang trace, labelled gap. Gravesite parcel 3/8mi east not modeled

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003173.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003173.pdf (cache conflation/missoula-singles-churn/cache/82003173-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 bespoke sculpt from Section 7 + photos, rooted in Overture 2026-12-16.0 footprint
- render2 largest render-vs-photo discrepancy fixed (roof/orientation/porch/viewpoint per script comments)
- render3 same-agent critical judge pass fix applied; scores below

### Critical judge (same-agent second pass, depth 2/2 — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 3.5, 'materials': 4, 'footprintFit': 3} mean 3.7. Footprint-fit <2.5 => held demote.

### Gaps
- ML footprint 8.6x6.0m oversize vs nominal 24x16ft; labelled
- Gravesite parcel not modeled
- Log channelling as course bands

Result: finished models/montana/lake/models-by-gers/f335be51-a1d9-4cfd-a0c6-c22a6251e647.gltf bytes=32426 sha256=ff19702ac3d343c0e382ef5d45c84600d9922935f90c92fe8dd4a0deb261fdbe
