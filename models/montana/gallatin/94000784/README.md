---
nrhp_ref: '94000784'
nrhp_refs_all:
- '94000784'
name: Flaming Arrow Lodge
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 15521 Bridger Canyon Rd.
gers_id: 30a6c11d-8ea6-4d92-8582-813aec24f6e4
status: finished
publishable: true
held_reason: null
lon: -110.88496091818182
lat: 45.809524190909094
eave_height_m: 4.93
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000784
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
  footprint_mismatch: 'Major-ish: Overture polygon 37x25m irregular/rotated vs text 65x110ft (19.8x33.5m);
    width inflated, terrace/veranda apparently merged. Model is text-size lodge rotated 13deg to footprint
    long axis plus west veranda, extending slightly beyond polygon west/south; not fabricated to fit polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000784.py
model_file: models/montana/gallatin/models-by-gers/30a6c11d-8ea6-4d92-8582-813aec24f6e4.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.88496091818182
  lat: 45.809524190909094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000ee30dc6fa3b85bc04397cba1a0e74640bec3488aa3b85bc0e374ed66a1e746403461a010a6b85bc072497abda0e746408ddab39da5b85bc02c335b689de7464082a2c38da5b85bc015f18c6c9de746405eb5d727a5b85bc0162b0f779ae746408ffd2c96a2b85bc0459506239be746404d6ac3bca2b85bc0b045c1429ce746400ee9013d9eb85bc068efe76f9de746407ffd6bd49eb85bc036fd7ed6a1e74640ee30dc6fa3b85bc04397cba1a0e74640
  bbox:
  - -110.8851358
  - 45.8094014
  - -110.8846581
  - 45.8096264
  index_anchor_offset_m: 5.33
---

# 94000784 — Flaming Arrow Lodge

15521 Bridger Canyon Rd., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `30a6c11d-8ea6-4d92-8582-813aec24f6e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000784.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- low profile one-story lodge is a large linear rectangular structure
- east and west ends of the lodge roof are articulated with cross-gables that are infilled at each exterior re-entrant corner with lower sloped hipped corners
- large open-sided veranda that wraps around the western end of the lodge
- Two small eave dormers articulate the roof line of the west elevation, and larger single wall dormers are centered on the north and south elevations
- main lodge 65 by 110 feet in size
- current roofing is of forest green standing seam metal

## Footprint mismatch

Major-ish: Overture polygon 37x25m irregular/rotated vs text 65x110ft (19.8x33.5m); width inflated, terrace/veranda apparently merged. Model is text-size lodge rotated 13deg to footprint long axis plus west veranda, extending slightly beyond polygon west/south; not fabricated to fit polygon.

## Gaps

- Hipped re-entrant corners at cross-gable ends approximated by intersecting cross-gable eaves, not true hip geometry.
- V-wing log corner projections simplified to stacked log-end blocks at main corners only.
- Interior division (west social / center dining / east residential) expressed only via window sizes; screened porches in 1934 quote not clearly extant in photos, modeled as open veranda per Section 7.
- Heights by photo proportion; Overture 4.93m below ridge and not used as total.
- Snow-covered photos obscure terrace/foundation detail at west.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
