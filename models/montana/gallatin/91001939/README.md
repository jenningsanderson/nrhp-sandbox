---
nrhp_ref: '91001939'
nrhp_refs_all:
- '91001939'
name: Green, Jesse R., Homestead
state: montana
county: Gallatin
county_slug: gallatin
city: Trident
address: 6 mi. NE of Trident
gers_id: b7d3a2d3-e5ac-403f-b1a8-2027430cf30b
status: finished
publishable: true
held_reason: null
lon: -111.369512
lat: 45.9852585
eave_height_m: 3.3
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001939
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
  footprint_mismatch: 'MAJOR: Overture ML footprint is a 7.8x7.4m axis-aligned square, too small/square
    for the ~11m-wide cross-gabled house plus front/back porches in Photos pp.3,5,7, and may be only part
    of or another building in the 15-resource homestead complex. Sculpted evidence form (11x7m + porches,
    north front) centered on polygon; on-map placement/scale approximate pending corrected footprint.
    Eave 3.2m vs Ove…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001939.py
model_file: models/montana/gallatin/models-by-gers/b7d3a2d3-e5ac-403f-b1a8-2027430cf30b.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.369522
  lat: 45.9852518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000af65fe7a6d75bc0ce1951da1bfe464058c7f143a5d75bc0ce1951da1bfe464058c7f143a5d75bc056815a0c1efe46400af65fe7a6d75bc056815a0c1efe46400af65fe7a6d75bc0ce1951da1bfe4640
  bbox:
  - -111.369562
  - 45.985225
  - -111.369462
  - 45.985292
  index_anchor_offset_m: 1.07
---

# 91001939 — Green, Jesse R., Homestead

6 mi. NE of Trident, Trident, Gallatin County, Montana.

Status **finished**. GERS `b7d3a2d3-e5ac-403f-b1a8-2027430cf30b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001939.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- composed of eleven buildings and four structures
- originally a one-story frame house of rectangular massing with a wood shingled gable roof and central stovepipe
- clad with horizontal clapboard siding and simple cornerboards
- features 1-over-l, double-hung windows with simple cornices
- A wing was added onto the eastern side of the residence in 1916
- A brick chimney was part of the addition; front and back porches were also built

## Footprint mismatch

MAJOR: Overture ML footprint is a 7.8x7.4m axis-aligned square, too small/square for the ~11m-wide cross-gabled house plus front/back porches in Photos pp.3,5,7, and may be only part of or another building in the 15-resource homestead complex. Sculpted evidence form (11x7m + porches, north front) centered on polygon; on-map placement/scale approximate pending corrected footprint. Eave 3.2m vs Overture ML height 3.3m; ridge 6.3m, chimney top 7.0m total.

## Gaps

- Only main residence modeled; other 10 contributing buildings + 4 structures (pumphouse, smokehouse, bunkhouse, outhouse, chicken coops, chip house, hay shed, garage, workshop, barn, mangers, corrals, cook car) not modeled - complex/district flag.
- Text says 1916 wing on eastern side, but Photos p.5 north elevation shows cross-gable at viewer's right (west end looking south); photo governed placement, text/photo conflict flagged - east/west gable window assignments mirrored accordingly.
- House width/depth estimated from photos (no dimensions in text); colors from B/W photos + clapboard/shingle materials, exact paint color unknown.
- Back porch/cellar door placement partly inferred from text; south elevation not photographed clearly.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
