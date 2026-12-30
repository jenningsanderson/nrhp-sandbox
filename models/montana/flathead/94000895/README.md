---
nrhp_ref: '94000895'
nrhp_refs_all:
- '94000895'
name: Kalispell--American Laundry
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 121 First Ave. E.
gers_id: dd7bc128-c103-44b1-9cd9-aa361f274178
status: finished
publishable: true
held_reason: null
lon: -114.31130978888889
lat: 48.197598955555556
eave_height_m: 9.0
total_height_m: 5.88
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000895
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: footprint 43m long with stepped south lobe merging east/south neighbours.
    West front edge 15.3m is true facade (photo proportion); sculpted 15.3x28m rectangle east from west
    front, merged remainder excluded. Depth inferred, flagged in gaps.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000895.py
model_file: models/montana/flathead/models-by-gers/dd7bc128-c103-44b1-9cd9-aa361f274178.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31130978888889
  lat: 48.197598955555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 010300000001000000090000006ae3e36eeb935cc06d0377a04e19484037ba9404f2935cc044d2b8814c1948405b20e637f1935cc04c45741948194840c2c3b46fee935cc0049376fe4819484033969f0aee935cc065e99ed046194840a0168387e9935cc0f36f3c44481948409b8d9598e7935cc06aa09ee348194840065559cae8935cc09696917a4f1948406ae3e36eeb935cc06d0377a04e194840
  bbox:
  - -114.3116466
  - 48.1974736
  - -114.3110105
  - 48.197738
  index_anchor_offset_m: 1.55
---

# 94000895 — Kalispell--American Laundry

121 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `dd7bc128-c103-44b1-9cd9-aa361f274178`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000895.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The one-story orange brick commercial building has a stepped, parapeted roof with concrete and metal coping
- red brick trim (primarily soldier rows in a belt above the awning and below the windows on the front elevation)
- a metal awning supported by wooden brackets
- terra cotta signboard above the front entrance
- The multi-paned windows are fixed units with transoms and are arranged in groups of two and three
- The original front double doors have been replaced with a single door with sidelights

## Footprint mismatch

MAJOR: footprint 43m long with stepped south lobe merging east/south neighbours. West front edge 15.3m is true facade (photo proportion); sculpted 15.3x28m rectangle east from west front, merged remainder excluded. Depth inferred, flagged in gaps.

## Gaps

- Depth 28m inferred from front/central/rear plan + side photo proportion; no dimension in text.
- Parapet 4.9m/stepped 5.88m by door proportion; manifest 9.0m class-default rejected for one story.
- North/south side window placement inferred; south painted wall from photo p.3.
- Signboard blank (no lettering); 1927 rear addition removed per text, not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
