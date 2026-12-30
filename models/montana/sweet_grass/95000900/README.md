---
nrhp_ref: '95000900'
nrhp_refs_all:
- '95000900'
name: St. Mark's Episcopal Church
state: montana
county: Sweet Grass
county_slug: sweet_grass
city: Big Timber
address: W. Fourth Ave.
gers_id: f8bd0a4a-fceb-441c-b538-a22479132fa2
status: finished
publishable: true
held_reason: null
lon: -109.95365039999999
lat: 45.831495419999996
eave_height_m: 4.62
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000900
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint is a plain rotated rectangle 18.0x7.9m (nave+apse length fits, width
    is nave only): NE vestibule/sacristy ells project ~2.3m beyond polygon and inset apse is not in polygon;
    ells modeled per text/photos and flagged. Text plan 52x36ft: 36ft width likely includes ells, nave
    kept at footprint 7.9m (photo gable ratio agrees). Overture ML height 4.62m is about eave only; ridge
    8.3/flue 9.0m…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95000900.py
model_file: models/montana/sweet_grass/models-by-gers/f8bd0a4a-fceb-441c-b538-a22479132fa2.gltf
index: models/montana/sweet_grass/index.yaml
anchor:
  lon: -109.95365039999999
  lat: 45.831495419999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000032b32a1d077d5bc05125146c6dea4640ddd90d91097d5bc0139f967a71ea4640fad577d90a7d5bc0a35fb6f86fea46404faf9465087d5bc0e1e533ea6bea464032b32a1d077d5bc05125146c6dea4640
  bbox:
  - -109.9537872
  - 45.8314183
  - -109.9535592
  - 45.8315881
  index_anchor_offset_m: 1.97
---

# 95000900 — St. Mark's Episcopal Church

W. Fourth Ave., Big Timber, Sweet Grass County, Montana.

Status **finished**. GERS `f8bd0a4a-fceb-441c-b538-a22479132fa2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000900.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- built of cut-block native limestone, mauve-gray in color, with window dressings of a like stone of yellowish cast
- concrete water table was poured around the perimeter of the church; it has a sloping top
- main block of the church, containing the nave, is rectangular in plan and is covered with a front gable roof of wood shingles with flush eaves on the gable ends
- rectangular apse, one-bay deep
- large circular window set high in the gable end
- northeast elevation functions as the front of the church

## Footprint mismatch

Footprint is a plain rotated rectangle 18.0x7.9m (nave+apse length fits, width is nave only): NE vestibule/sacristy ells project ~2.3m beyond polygon and inset apse is not in polygon; ells modeled per text/photos and flagged. Text plan 52x36ft: 36ft width likely includes ells, nave kept at footprint 7.9m (photo gable ratio agrees). Overture ML height 4.62m is about eave only; ridge 8.3/flue 9.0m by photo proportion. Dallman Hall (separate moved schoolhouse, photo p.13) not modeled and not in footprint.

## Gaps

- Ell dimensions estimated from photos; no dimensions in text.
- Stained-glass colors/emblems not modeled; windows dark red-brown, doors bright red share accent material compromise.
- Water table modeled uniform height; photo shows taller exposure on sloping SE side.
- Circular window concentric/cross-and-crown glazing simplified to ring+cross mullions.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
