---
nrhp_ref: '72000740'
nrhp_refs_all:
- '72000740'
name: Parmly Billings Memorial Library
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 2822 Montana Ave.
gers_id: d1249c92-bacd-4642-8eab-76fec53df4c8
status: finished
publishable: true
held_reason: null
lon: -108.50559494193548
lat: 45.78067564516129
eave_height_m: 8.18
total_height_m: 16.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000740.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000740.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000740
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: detailed OSM footprint (main/west block, narrower offset east wing, two
    round NW turrets) approximated as rectangles+cylinders; turret centres/radii read from footprint bumps.
    No photo exists to verify the join beyond name/address/footprint form.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/72000740.py
model_file: models/montana/yellowstone/models-by-gers/d1249c92-bacd-4642-8eab-76fec53df4c8.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.50559494193548
  lat: 45.78067564516129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000001f000000506f46cd57205bc075e4edadede346405b2ed10f59205bc0f6741a0ef0e34640848da1525b205bc0039fd5b8ede3464084d2bc885b205bc086ab0320eee34640c54e1d505b205bc0390ebc5aeee34640a8f0564c5b205bc0f7a864a5eee3464042cc25555b205bc03ecbf3e0eee3464036d9507b5b205bc086ed821cefe34640963daeb25b205bc0a9674128efe346400de4d9e55b205bc05036e50aefe3464048b76fff5b205bc01b5135d5eee34640cb50700c5c205bc0c1f1c693eee34640367a90f95b205bc0df0a7261eee34640361bd0775c205bc0ec8a19e1ede34640777d8bf35c205bc039cc3c5eede34640064f7c105d205bc06fb1ec93ede346401eed6e545d205bc06fb1ec93ede346407d51cc8b5d205bc06f83da6fede34640d06630a15d205bc0ce2fef16ede346402f6f69905d205bc06393a1cfece346407102d3695d205bc0f82466acece34640129e75325d205bc02eaef199ece3464083b57b035d205bc0529e7939ece34640297b4b395f205bc02368cc24eae34640acec71955d205bc0fb986ac1e6e34640ea72ef8659205bc0e1308793eae346407972f2c759205bc0e7edbe19ebe346406707019e59205bc03a1a2c41ebe34640978b9d9559205bc070ffdb76ebe346404fc532a259205bc0fe15e8c9ebe34640506f46cd57205bc075e4edadede34640
  bbox:
  - -108.505812
  - 45.7804796
  - -108.505359
  - 45.7807634
  index_anchor_offset_m: 6.16
---

# 72000740 — Parmly Billings Memorial Library

2822 Montana Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `d1249c92-bacd-4642-8eab-76fec53df4c8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72000740.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- massive walls of rubble faced square sandstone characterize the Romanesque style
- Two turrets frame the staircase that leads to the central floor
- One turret is four stories, the fourth story being an open level encircled by a colonade of seven corinthian columns
- The other turret is three stories high and lacks the open colonade
- Although the present roof is asphalt shingled, the original was red Spanish tile
- Two additional wings were added to the library since its initial construction

## Footprint mismatch

Minor: detailed OSM footprint (main/west block, narrower offset east wing, two round NW turrets) approximated as rectangles+cylinders; turret centres/radii read from footprint bumps. No photo exists to verify the join beyond name/address/footprint form.

## Gaps

- TEXT-ONLY: Photos PDF is NPS not-yet-digitized placeholder and nomination text PDF (6 pp) contains no photographs; sculpted from text + footprint only.
- Which turret is the 4-story colonnade turret is not stated in text; NE turret modeled taller, identity provisional.
- Window bay counts/placement, entrance arch, turret conical caps and east-wing lower eave are inferred Romanesque, not sourced.
- Roof pitch/ridge (12.6m) and turret heights inferred from 'steep roof', story counts and Overture eave height 8.18m; present asphalt shingle modeled, original red Spanish tile noted in script.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
