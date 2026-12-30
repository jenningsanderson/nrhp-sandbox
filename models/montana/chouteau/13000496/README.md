---
nrhp_ref: '13000496'
nrhp_refs_all:
- '13000496'
name: Square Butte School
state: montana
county: Chouteau
county_slug: chouteau
city: Square Butte
address: NW corner od Diederick St. and Broadway
gers_id: 1e542544-2b88-45fc-8602-750c2aaa592e
status: finished
publishable: true
held_reason: null
lon: -110.20214605555556
lat: 47.516575055555556
eave_height_m: 4.76
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000496
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint includes non-historic west shed/garage extending 9.5m west of school vs
    23ft (7.0m) stated (photo shows carport overhang) and entry bay 4.8m wide vs 13ft (3.96m) stated;
    main block 17.8x9.0m matches stated 58x29.5ft. Shed modeled lower and labeled non-historic.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/13000496.py
model_file: models/montana/chouteau/models-by-gers/1e542544-2b88-45fc-8602-750c2aaa592e.gltf
index: models/montana/chouteau/index.yaml
anchor:
  lon: -110.20214605555556
  lat: 47.516575055555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000020c95125ef8c5bc0784bcd7921c247407e079a2af38c5bc05a04108821c2474042621635f38c5bc0032d13341cc24740e523ce2fef8c5bc02174d0251cc24740fd659c2bef8c5bc04a777c201ec247403e9de1bcee8c5bc020f8ce1e1ec24740805e5dbaee8c5bc09d418d8c1fc247403e271829ef8c5bc03101648d1fc2474020c95125ef8c5bc0784bcd7921c24740
  bbox:
  - -110.2023442
  - 47.516484
  - -110.2020708
  - 47.5166483
  index_anchor_offset_m: 4.69
---

# 13000496 — Square Butte School

NW corner od Diederick St. and Broadway, Square Butte, Chouteau County, Montana.

Status **finished**. GERS `1e542544-2b88-45fc-8602-750c2aaa592e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000496.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular footprint that measures 58 ft. (north-south) by 29 ft. 6 in. (east-west)
- full-height, centered entrance bay measuring 13 ft. (north-south) by 7 ft. (east-west) projects east
- one main story above a daylight basement
- yellow-brick building displays a running bond pattern
- minimal castellation across the tan brick parapet
- bell chamber opening faces east and measures 44 inches by 44 inches

## Footprint mismatch

Footprint includes non-historic west shed/garage extending 9.5m west of school vs 23ft (7.0m) stated (photo shows carport overhang) and entry bay 4.8m wide vs 13ft (3.96m) stated; main block 17.8x9.0m matches stated 58x29.5ft. Shed modeled lower and labeled non-historic.

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed are those embedded in nomination Text PDF pp.40-51
- Heights by photo proportion (parapet 7.2m, entry parapet 8.0m); Overture ML height 4.76m rejected as too low for main story over daylight basement
- Playground equipment (contributing structure) not modeled; building only
- Window sash patterns simplified (9/9 and 3/3 suggested by mullions, not full lite geometry)
- West shed interior/vehicle opening is a dark recess panel, not an open bay

## Judge / review summary

_No judge/review summary recorded in index.yaml._
