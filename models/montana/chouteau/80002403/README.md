---
nrhp_ref: '80002403'
nrhp_refs_all:
- '80002403'
name: Baker, I. G., House
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 1604 Front St.
gers_id: 705f6643-e338-440a-abbb-5fafc82ecc85
status: finished
publishable: true
held_reason: null
lon: -110.66628622272728
lat: 47.81882850454545
eave_height_m: 8.05
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002403
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: rotated footprint rectangle 13.7x12.8m fits 46ft front and depth incl. portico/rear
    porch, but SE edge is irregular ML outline; model is regular 14.0x11.6m house + portico aligned to
    NE front edge (144.8deg), front NE to Front St.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002403.py
model_file: models/montana/chouteau/models-by-gers/705f6643-e338-440a-abbb-5fafc82ecc85.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.66628622272728
  lat: 47.81882850454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 0103000000010000001600000053f9e81ea3aa5bc05a8fb1c9d0e847405e3f0e94a5aa5bc023e6481dd3e847409f115b30a7aa5bc060ae450bd0e847405df4baeaa6aa5bc0728f00c9cfe8474004368c27a7aa5bc0cc081456cfe84740cf818a4fa6aa5bc0f06e6589cee84740f29f2413a6aa5bc02bb528fdcee8474094cb35bba4aa5bc09757aeb7cde847403539c65fa4aa5bc085002a66cee847409a01d30ea4aa5bc09de6d319cee847404703780ba4aa5bc049e87816cee84740712601c5a3aa5bc04fa5b09ccee847407d47e8c2a3aa5bc03763e2a0cee84740acb47ba8a3aa5bc0194a37d3cee84740b8be5994a3aa5bc0d8b6cdf9cee84740a66a717ca3aa5bc03d201a27cfe84740b28b587aa3aa5bc025de4b2bcfe84740a70e4d34a3aa5bc096dbacb0cfe84740e8cfc831a3aa5bc01359b5b5cfe847403bce2335a3aa5bc0665710b9cfe84740d6051786a3aa5bc04e716605d0e8474053f9e81ea3aa5bc05a8fb1c9d0e84740
  bbox:
  - -110.6664544
  - 47.818778
  - -110.6662061
  - 47.8189427
  index_anchor_offset_m: 4.83
---

# 80002403 — Baker, I. G., House

1604 Front St., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `705f6643-e338-440a-abbb-5fafc82ecc85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002403.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story four-room rectangular building of adobe covered with clapboard siding
- 46 feet long by 38 feet wide
- four windows across the front with a door in the center
- leanto or catslide gabled roof
- front portico extends almost across the front supported by four columns with a shed roof
- enclosed rear porch four feet wide has been added across the entire back

## Footprint mismatch

Minor: rotated footprint rectangle 13.7x12.8m fits 46ft front and depth incl. portico/rear porch, but SE edge is irregular ML outline; model is regular 14.0x11.6m house + portico aligned to NE front edge (144.8deg), front NE to Front St.

## Gaps

- Overture ML height 8.05m rejected for one-story house (adjacent building in p.1); eave 3.35/ridge 5.55/rear eave 2.55 by photo proportion
- Rear enclosed-porch fenestration inferred (no rear photo); south end window inferred, north end plain per p.3
- Left extension modeled as slight front projection per S7; exact plan not in photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
