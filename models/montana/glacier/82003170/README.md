---
nrhp_ref: '82003170'
nrhp_refs_all:
- '82003170'
name: Holy Family Mission
state: montana
county: Glacier
county_slug: glacier
city: Browning
address: E of Browning
gers_id: acf5f14f-9a5f-4acc-a681-1e28b963874b
status: finished
publishable: true
held_reason: null
lon: -112.74441911428572
lat: 48.48179972857143
eave_height_m: 4.17
total_height_m: 12.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003170
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003170.py
model_file: models/montana/glacier/models-by-gers/acf5f14f-9a5f-4acc-a681-1e28b963874b.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -112.74441911428572
  lat: 48.48179972857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000004dc0af91a42f5cc0fc3b365daa3d4840643090b1a42f5cc05b58dc24ab3d4840061a225da22f5cc0a204a2ccab3d484071e481c8a22f5cc0bfb5b86bae3d48404b89c9c0a62f5cc0e9c4d44cad3d4840feee1d35a62f5cc002b7eee6a93d48404dc0af91a42f5cc0fc3b365daa3d4840
  bbox:
  - -112.7445528
  - 48.4817475
  - -112.7442849
  - 48.4818854
  index_anchor_offset_m: 3.16
---

# 82003170 — Holy Family Mission

E of Browning, Browning, Glacier County, Montana.

Status **finished**. GERS `acf5f14f-9a5f-4acc-a681-1e28b963874b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003170.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Mission grounds cover an area of approximately 44 acres
- On the grounds are two stone dormitories, one brick church, several outbuildings and corrals and a cemetery
- Mission Church: Built in 1937 with funds from the Marquette League specifically earmarked for chapel construction
- One story, blonde brick building on concrete foundation with wood-shingled roof. Exterior butressing
- Pyramidal roofed belfry above central entrance
- Arched windows with fixed, single pane, textured glass and wooden pull-outs at bottom for ventilation

## Gaps

- COMPLEX: 8 contributing buildings; this glTF is the 1937 Mission Church only. Girls'/boys' dormitories, bakery, barns, outbuildings and cemetery are not modeled -- coordinator should not present this as the whole Holy Family Mission complex.
- FOOTPRINT PROVISIONAL: matched Microsoft ML footprint (low confidence, close runner-up, NRHP point 289 m away) is an 18.2x10.7 m rotated outline, ML height 4.17 m; identity as the church is inferred from plan/height consistency with the 1-story 6-bay church vs 2.5-story dormitories, not confirmed. Model rotated 12 degrees to footprint long axis.
- No church dimensions in text; nave 15.6x9.2 m + tower, eave 4.6 m / ridge 7.9 m / belfry 11.6 m inferred from footprint + photo proportions.
- Textured glass flat accent; wooden window pull-outs, bell, and interior altar not modeled; blonde brick color from text (B/W photos).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
