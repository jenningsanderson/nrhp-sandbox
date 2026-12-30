---
nrhp_ref: '94000889'
nrhp_refs_all:
- '94000889'
name: Great Northern Railway Depot
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 15 Depot Loop
gers_id: 157a2862-3fa0-4a92-a3bc-b356a9649ded
status: finished
publishable: true
held_reason: null
lon: -114.3130925
lat: 48.1995552
eave_height_m: 5.99
total_height_m: 9.19
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000889.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000889.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000889
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture/OSM rectangle 35.17x12.97m is max extent only; actual plan stepped
    (centre depth 13m projecting mid-section, wings ~10.5m deep inset from rectangle edges). Centre eave
    6.0m/top 9.19m Overture-rooted; wing heights photo proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000889.py
model_file: models/montana/flathead/models-by-gers/157a2862-3fa0-4a92-a3bc-b356a9649ded.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.3130925
  lat: 48.1995552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000006825adf806945cc00561b8848d19484064c279820e945cc042e1fd028b1948408e5bcccf0d945cc0a33d5e488719484092beff4506945cc0fb7cefca891948406825adf806945cc00561b8848d194840
  bbox:
  - -114.3133856
  - 48.199441
  - -114.3128829
  - 48.1996313
  index_anchor_offset_m: 3.75
---

# 94000889 — Great Northern Railway Depot

15 Depot Loop, Kalispell, Flathead County, Montana.

Status **finished**. GERS `157a2862-3fa0-4a92-a3bc-b356a9649ded`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000889.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one- and two-story brick building with stucco exterior wall cladding
- The hipped roof is wood shingle and the foundation is concrete
- windows are one-over-one-light wooden double-hung units, and those on the second floor are slightly arched
- There are three doors on the north and two doors on the south
- The window sills are rough native rock
- waiting rooms in the sections flanking the projecting mid-section

## Footprint mismatch

Minor: Overture/OSM rectangle 35.17x12.97m is max extent only; actual plan stepped (centre depth 13m projecting mid-section, wings ~10.5m deep inset from rectangle edges). Centre eave 6.0m/top 9.19m Overture-rooted; wing heights photo proportion.

## Gaps

- Wing/centre plan split estimated from photos within footprint extent
- Sign lettering blank panel
- Platform/canopy detail minimal
- Stucco color from B/W photos + text, approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
