---
nrhp_ref: '86000377'
nrhp_refs_all:
- '86000377'
name: Upper Nyack Snowshoe Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: N side of Nyack Creek
gers_id: 1d609a8b-ba5e-4674-a102-990d4bc58628
status: finished
publishable: true
held_reason: null
lon: -113.56779286000001
lat: 48.54761506
eave_height_m: 6.5
total_height_m: 4.41
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000377
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM footprint is 55x33 m, about 13x the cabin in each dimension
    and unusable. Model sculpted at NRHP-stated size 4.27x7.32 m (14x18 ft + 6 ft porch) on footprint
    centroid, front south (inferred). Polygon must not be used for size or orientation.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000377.py
model_file: models/montana/flathead/models-by-gers/1d609a8b-ba5e-4674-a102-990d4bc58628.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.56779286000001
  lat: 48.54761506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d63730b951645cc0e4fe7e8c144648400618f1f851645cc0d35a87591e464840b8dcaa355e645cc0bb6070cd1d464840535c55f65d645cc0cc04680014464840d63730b951645cc0e4fe7e8c14464840
  bbox:
  - -113.5682501
  - 48.5474854
  - -113.567488
  - 48.5478012
  index_anchor_offset_m: 6.43
---

# 86000377 — Upper Nyack Snowshoe Cabin

N side of Nyack Creek, West Glacier, Flathead County, Montana.

Status **finished**. GERS `1d609a8b-ba5e-4674-a102-990d4bc58628`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000377.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story log cabin, measuring 14x18' with a 6' porch extension
- rests on a log alignment and stone pad foundation
- Logs are saddle notched, with square-cut crowns and some concrete chinking
- extended roof purlins are supported by vertical posts and a tie beam
- roof is covered with corrugated metal
- solid vertical wood door and wood-shuttered windows with metal bars and hinges

## Footprint mismatch

MAJOR: Overture/OSM footprint is 55x33 m, about 13x the cabin in each dimension and unusable. Model sculpted at NRHP-stated size 4.27x7.32 m (14x18 ft + 6 ft porch) on footprint centroid, front south (inferred). Polygon must not be used for size or orientation.

## Gaps

- Orientation inferred: front south toward Nyack Creek/trail (cabin on north side of creek); rejected footprint long axis is E-W.
- Side/rear shuttered window positions inferred (only front photo is exterior).
- Heights from photo proportion; manifest area-default 6.5/9.7 m rejected as impossible for 1-story cabin.
- Sign board modeled blank (lettering not modeled); colors from B&W photo.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
