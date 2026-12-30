---
nrhp_ref: '83001072'
nrhp_refs_all:
- '83001072'
name: Grand Pacific Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 118 W. Alder
gers_id: 31f895aa-dc58-45c5-9d8a-d600472146b5
status: finished
publishable: true
held_reason: null
lon: -113.9924893
lat: 46.87533195
eave_height_m: 9.6
total_height_m: 9.98
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001072
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor-moderate: Overture/OSM trapezoid NE jog segment (3.4m) is under-sized for
    the photo chamfer; chamfer face cut from N facade to top of E facade. Photo caption ''Looking southeast''
    treated as erroneous: image geometry (3-bay facade left, long facade right), E face 9.5m=3 bays, N
    face 45m, and entrance facing station (N) place chamfer at NE corner, camera NE looking SW.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001072.py
model_file: models/montana/missoula/models-by-gers/31f895aa-dc58-45c5-9d8a-d600472146b5.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9924893
  lat: 46.87533195
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000008000000639cbf09857f5cc0be55325b0d7047404906cab7887f5cc07a9cb34f11704740adc502ba8a7f5cc0e8f4bc1b0b704740d320bbc1867f5cc0676490bb0870474023748698817f5cc0f72ae8ac05704740775e74c3807f5cc05ba2693f087047405f4ab8eb807f5cc0c624123b09704740639cbf09857f5cc0be55325b0d704740
  bbox:
  - -113.9928422
  - 46.8751732
  - -113.9922341
  - 46.8755283
  index_anchor_offset_m: 11.17
---

# 83001072 — Grand Pacific Hotel

118 W. Alder, Missoula, Missoula County, Montana.

Status **finished**. GERS `31f895aa-dc58-45c5-9d8a-d600472146b5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001072.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The structure is trapezoidal in plan and is constructed with zero lot lines on all boundaries
- The first story is terminated by a simply detailed stone string course
- The second story is terminated by decorative brickwork in a diamond pattern of corbelled brick and a stone string course
- The third story exhibits brick quoining surrounding the windows with a stucco infill between windows
- surmounted by a bracketed cornice of wide overhang with a decorative pressed metal fascia
- storefront openings have been infilled and overlaid with a monolithic stucco finish

## Footprint mismatch

Minor-moderate: Overture/OSM trapezoid NE jog segment (3.4m) is under-sized for the photo chamfer; chamfer face cut from N facade to top of E facade. Photo caption 'Looking southeast' treated as erroneous: image geometry (3-bay facade left, long facade right), E face 9.5m=3 bays, N face 45m, and entrance facing station (N) place chamfer at NE corner, camera NE looking SW.

## Gaps

- Only one nomination photo; S/W elevations inferred from text 'detailing repeated on all facades'
- Diamond corbel band simplified to rotated-square geometry
- Lounge sign lettering blank panel
- Cornice brackets simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
