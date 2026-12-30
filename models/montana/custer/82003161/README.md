---
nrhp_ref: '82003161'
nrhp_refs_all:
- '82003161'
name: Miles, George M., House
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 28 S. Lake St.
gers_id: ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1
status: finished
publishable: true
held_reason: null
lon: -105.8378608
lat: 46.40746750909091
eave_height_m: 5.34
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003161
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 16x18.2m used as outer envelope; main body inset for W/S porch
    strips inside polygon, N protrusion read as sunporch, E strip as rear additions -- internal split
    is interpretation of text+photos.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003161.py
model_file: models/montana/custer/models-by-gers/ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.8378608
  lat: 46.40746750909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000b4df7fd09f755ac02e313b30253447407f3febd09f755ac08ec3aa8b25344740a335abe39d755ac09f008a912534474080d2f5e99d755ac0c7b546a929344740eaca67799e755ac09d3699a729344740144a157b9e755ac07f03498e2a344740aef199ec9f755ac09745178a2a3447401932c3eb9f755ac00ed8d5e429344740a8a1574da1755ac0bbd97ae12934474036453646a1755ac04673092c25344740b4df7fd09f755ac02e313b3025344740
  bbox:
  - -105.8379701
  - 46.4073844
  - -105.8377618
  - 46.4075487
  index_anchor_offset_m: 1.04
---

# 82003161 — Miles, George M., House

28 S. Lake St., Miles City, Custer County, Montana.

Status **finished**. GERS `ff57ad19-f061-49ef-a8d2-b0f7d4d2e5b1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003161.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story, irregularly massed frame house
- This is a house of seven gables
- Two of the front gables are gambrel ended
- Decorative diamond cut shingles are used on the gable ends
- Two bulls-eye windows frame the paired 1/1 double hung windows in the large gambrel dormer
- L-shaped balustraded porch runs the entire length of the front, wrapping around the southwestern corner

## Footprint mismatch

Minor: footprint 16x18.2m used as outer envelope; main body inset for W/S porch strips inside polygon, N protrusion read as sunporch, E strip as rear additions -- internal split is interpretation of text+photos.

## Gaps

- Photos p.1 is a 1978 sketch of the front (junipers obscured it), not a photograph; front composition is sketch+text evidence, labeled as such
- Exact count/placement of the seven gables and rear addition volumes inferred from sketch + S/E photos; rear (east) elevation simplified
- Wall color not stated in text; cream/white from B&W photos (light siding) is inference
- Eave/ridge heights by photo proportion; Overture ML height 5.34m treated as eave-ish

## Judge / review summary

_No judge/review summary recorded in index.yaml._
