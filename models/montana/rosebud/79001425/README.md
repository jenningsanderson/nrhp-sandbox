---
nrhp_ref: '79001425'
nrhp_refs_all:
- '79001425'
name: Rosebud County Deaconess Hospital
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: N. 17th Ave
gers_id: 00c2083f-d51f-412c-bda6-d8fb7ee00bfa
status: finished
publishable: true
held_reason: null
lon: -106.67021942222222
lat: 46.27137712222222
eave_height_m: 6.5
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001425
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is the merged modern hospital complex (74x76 m, 2,053
    m2, three wings on rotated Forsyth grid), not the 1921 block. Historic ~27x13 m block sculpted at
    evidence size (2nd floor 4,000 sq ft) aligned NW-SE, front SW, solarium SE, centred on footprint centroid;
    which modern wing, if any, is the 1921 block is unverified from the nomination alone.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001425.py
model_file: models/montana/rosebud/models-by-gers/00c2083f-d51f-412c-bda6-d8fb7ee00bfa.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.67021942222222
  lat: 46.27137712222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000001b000000c68844a1e5aa5ac03e7cf4e1b4224740a4a42ce8e2aa5ac08a558330b722474011c3b3a9dfaa5ac011aedbfbaf22474030134548ddaa5ac046e97706b2224740c339d9bce0aa5ac0cb5246b7b922474039984d80e1aa5ac01261681ab9224740ce99a37de2aa5ac03bee4a81bb2247404501ecede0aa5ac0db83b5d6bc2247400fbadffce1aa5ac09ed55d34bf2247402306cb22deaa5ac0c071be7dc22247406af40fc7dfaa5ac0121cf22ac62247403e7ac37de4aa5ac0b4dda925c22247407ebf3d74e6aa5ac0596c938ac6224740175eee38eaaa5ac00147a753c32247405864856ceaaa5ac0a8cd93c6c322474057cede19edaa5ac06d31e47dc12247402234828debaa5ac0516c6006be22474019af7955e7aa5ac0af20729fc1224740b41ab73de6aa5ac06319d12cbf224740aecd10d8e6aa5ac01b9b1da9be224740e4422fede5aa5ac0ffa14f9abc224740e92d7997e6aa5ac06a2a3009bc2247401f16c506e6aa5ac06b8c8cc4ba22474054f8d802e7aa5ac095f7ccedb9224740fbb20f0de6aa5ac0310a82c7b722474066c28aaee6aa5ac0438f183db7224740c68844a1e5aa5ac03e7cf4e1b4224740
  bbox:
  - -106.6707215
  - 46.2709956
  - -106.669756
  - 46.271684
  index_anchor_offset_m: 5.37
---

# 79001425 — Rosebud County Deaconess Hospital

N. 17th Ave, Forsyth, Rosebud County, Montana.

Status **finished**. GERS `00c2083f-d51f-412c-bda6-d8fb7ee00bfa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001425.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two story structure, with a daylight basement
- classical entrance and finely detailed wood pediment
- solarium with exposure to the east, south and west
- Stone medallions are inset into the masonry between the main floor and second floor windows
- wood shingled hip roof
- red brick with raked joints layed in an English bond

## Footprint mismatch

MAJOR: Overture footprint is the merged modern hospital complex (74x76 m, 2,053 m2, three wings on rotated Forsyth grid), not the 1921 block. Historic ~27x13 m block sculpted at evidence size (2nd floor 4,000 sq ft) aligned NW-SE, front SW, solarium SE, centred on footprint centroid; which modern wing, if any, is the 1921 block is unverified from the nomination alone.

## Gaps

- Wing identity/position within merged complex unverified; model centred, not placed on a specific modern wing
- Aluminum fire exit on south elevation and east ramp nosing described but not modeled in detail
- Window sash pattern inferred (double-hung); AC units/storm windows in photos omitted
- Heights by photo proportion; no dimensioned height in text; chimneys 12.2 m above ridge

## Judge / review summary

_No judge/review summary recorded in index.yaml._
