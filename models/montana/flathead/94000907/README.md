---
nrhp_ref: '94000907'
nrhp_refs_all:
- '94000907'
name: Reid--Kent House
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 246 8th Ave. W.
gers_id: 7f419e16-8d79-4a5b-8889-f6488575818f
status: finished
publishable: true
held_reason: null
lon: -114.32492264
lat: 48.19413982
eave_height_m: 2.82
total_height_m: 8.43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000907.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000907.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000907
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: Overture/OSM rectangle 9.65x7.64m is the main block only, simplified.
    Enclosed SE porch (+0.85m east), east/south projecting bays (+0.6m) and west lean-to (-1.27m west)
    project beyond the polygon in the model, per photos/text.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000907.py
model_file: models/montana/flathead/models-by-gers/7f419e16-8d79-4a5b-8889-f6488575818f.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.32492264
  lat: 48.19413982
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000dfad878acc945cc0a264cd23da1848407ae81615cc945cc003bbf5f5d7184840f2ae1f07ca945cc0e45993b8d81848406fb65e78ca945cc0ae8218e8da184840dfad878acc945cc0a264cd23da184840
  bbox:
  - -114.3249842
  - 48.1940906
  - -114.3248308
  - 48.1941805
  index_anchor_offset_m: 1.24
---

# 94000907 — Reid--Kent House

246 8th Ave. W., Kalispell, Flathead County, Montana.

Status **finished**. GERS `7f419e16-8d79-4a5b-8889-f6488575818f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000907.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- roof has both gable and hip sections, and there are several small cross gables
- Decorative shingles in the gable ends
- cornice-line dentils
- projecting square bay window on the east with a stained glass transom
- bay window on the south
- siding is wood shiplap

## Footprint mismatch

Moderate: Overture/OSM rectangle 9.65x7.64m is the main block only, simplified. Enclosed SE porch (+0.85m east), east/south projecting bays (+0.6m) and west lean-to (-1.27m west) project beyond the polygon in the model, per photos/text.

## Gaps

- Rear shed (photos pp.9,11) not modeled; south porch removed before nomination, not modeled.
- West wing/lean-to form interpreted from p.1 + text (T-plan lower rear wing, west utility room); exact plan not documented.
- North/west fenestration partly inferred where vegetation obscures photos.
- Eave 4.5m/peak 7.7m/chimney 8.43m by photo proportion; ML height 2.82m and manifest total 4.37m rejected as far too low.
- Iteration 1-2 scratch renders were cleaned from shared scratch by a concurrent batch before copying; iteration findings recorded below, final-iteration renders retained.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
