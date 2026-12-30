---
nrhp_ref: '86000682'
nrhp_refs_all:
- '86000682'
name: US Post Office and Courthouse--Havre Main
state: montana
county: Hill
county_slug: hill
city: Havre
address: 306 Third Ave.
gers_id: d36ad1f3-5209-4867-ac98-26d1b9c57174
status: finished
publishable: true
held_reason: null
lon: -109.67923059166667
lat: 48.551240666666665
eave_height_m: 9.94
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000682
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint rooted for main block (32.3m front, ~20.3m depth) and rear
    wing; modeled rear wing is a clean rectangle u[-6,4] x v[8.2,19] + platform, simplifying the polygon
    rear jog and omitting the angled 1982 T-111 platform extension.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000682.py
model_file: models/montana/hill/models-by-gers/d36ad1f3-5209-4867-ac98-26d1b9c57174.gltf
index: models/montana/hill/index.yaml
anchor:
  lon: -109.67923059166667
  lat: 48.551240666666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000c00000095151e8f746b5bc0727f3f468a46484066660bad736b5bc0e4011bc693464840cf215ff8776b5bc0ba68c8789446484045f69c4f786b5bc0fd7d6bcc90464840c741ae797a6b5bc0c850042791464840155223997a6b5bc0bc7a70d28f464840262da6e37b6b5bc0ce2d196c8f4648400ea6bcb17b6b5bc0e1fa66518e464840271cd5447a6b5bc05e02a6c28e4648406928a4eb786b5bc06ade718a8e464840c29e1b3f796b5bc07d9d8a0a8b46484095151e8f746b5bc0727f3f468a464840
  bbox:
  - -109.6794366
  - 48.5510948
  - -109.6789353
  - 48.551406
  index_anchor_offset_m: 2.44
---

# 86000682 — US Post Office and Courthouse--Havre Main

306 Third Ave., Havre, Hill County, Montana.

Status **finished**. GERS `d36ad1f3-5209-4867-ac98-26d1b9c57174`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000682.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- nine-bayed front facade is faced with red brick and detailed by limestone
- slightly projecting portico supported by a Greek Corinthian colonnade of colossal order, which rises to the parapet of the second story
- A third story, which was designed after the building was under construction, is set back from the second story parapet
- central section of the third floor is articulated by its slight projection and triangular-pedimented gable roof which is flanked by hipped roof sections
- The wings are topped by a hipped roof with the elevator penthouse extending above the north wing
- four free-standing limestone columns

## Footprint mismatch

Minor: OSM footprint rooted for main block (32.3m front, ~20.3m depth) and rear wing; modeled rear wing is a clean rectangle u[-6,4] x v[8.2,19] + platform, simplifying the polygon rear jog and omitting the angled 1982 T-111 platform extension.

## Gaps

- Heights: parapet 10.1m, gable ridge 14.3m, penthouse 15.2m by photo proportion; Overture ML 9.94m approx parapet only, placeholder total 13.14m superseded.
- Penthouse exact plan/height inferred from photos pp.1/3 (text: elevator penthouse above north wing).
- 1982 angled T-111 loading-platform extension not modeled; rear wing exact jog simplified.
- Rear third-story stucco sections modeled in brick (single wall material).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
