---
nrhp_ref: '06000744'
nrhp_refs_all:
- '06000744'
name: Chief Mountain Border Station and Quarters
state: montana
county: Glacier
county_slug: glacier
city: Babb
address: MT 17 at Canadian Border, Glacier National Park
gers_id: 087d5211-bc3a-4a74-b7bf-54b5aa9702c3
status: finished
publishable: true
held_reason: null
lon: -113.66038452727274
lat: 48.9967829
eave_height_m: 5.0
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000744.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000744.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000744
quality:
  verdict: finished
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint is a clean rotated T+canopy (local 23.8x21.8m) fitting the
    plan; documented 94x64ft (28.6x19.5m) presumably includes canopy/terraces differently. Model follows
    footprint T.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000744.py
model_file: models/montana/glacier/models-by-gers/087d5211-bc3a-4a74-b7bf-54b5aa9702c3.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.66038452727274
  lat: 48.9967829
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b000000fd0571d4406a5cc06045a1c0967f48402668dd50426a5cc06a9f330e9a7f4840245c6d6a456a5cc0d6d127a8977f4840ace0b721466a5cc06486d73f997f4840b8e45d9a476a5cc0a6d7c11c987f4840e943bc1a456a5cc0325de38e927f48405ad427b9436a5cc0ba545ba0937f48400dd81f72446a5cc031c73c3c957f4840d2c5a695426a5cc0000f56ad967f4840731c2e28426a5cc0660811ba957f4840fd0571d4406a5cc06045a1c0967f4840
  bbox:
  - -113.6606203
  - 48.9966601
  - -113.6602069
  - 48.9968889
  index_anchor_offset_m: 5.63
---

# 06000744 — Chief Mountain Border Station and Quarters

MT 17 at Canadian Border, Glacier National Park, Babb, Glacier County, Montana.

Status **finished**. GERS `087d5211-bc3a-4a74-b7bf-54b5aa9702c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000744.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- symmetrical one and one-half story building
- T-shape building approximately 94' x 64' in size
- front facade of the building faces east to SH 17
- canopy overhang for border inspection purposes and has two lanes for traffic
- end of the canopy overhang is supported by two heavy stone columns
- All of the siding is dark brown with trim elements painted white

## Footprint mismatch

Minor: OSM footprint is a clean rotated T+canopy (local 23.8x21.8m) fitting the plan; documented 94x64ft (28.6x19.5m) presumably includes canopy/terraces differently. Model follows footprint T.

## Gaps

- TEXT+PLAN ONLY: Photos PDF is NPS not-digitized placeholder and Text PDF contains only photo captions (pp.27-29); no nomination photos viewed. Site plan p.23 and floor plan p.24 viewed instead.
- Roof form simplified to stem gable + cross gable with shed dormers; text describes multitude of side-gable/hip/shed surfaces not fully recoverable without photos.
- Window counts grouped/simplified from S7 counts (east 12, north 29, south 25, west triples) rather than exact placement.
- Heights inferred (eave 4.4m, ridge 7.5m); manifest area-default 5.0/8.2m not used.
- Contributing garage, pump house and water tank not modeled (separate resources).
- Fire escapes, access ramp and security devices omitted/simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
