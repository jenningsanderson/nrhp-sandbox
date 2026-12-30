---
nrhp_ref: '87001805'
nrhp_refs_all:
- '87001805'
name: Busch House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 224 N. Church
gers_id: 0d028abf-1dc0-48f5-bfea-c018d8b26a82
status: finished
publishable: true
held_reason: null
lon: -111.02995748333335
lat: 45.68233025
eave_height_m: 5.28
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001805
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Moderate: OSM footprint 15.3m E-W x 11.1m N-S is deep for the facade; west ~11m
    modeled as main block with half-hexagonal bay in the SW chamfer, east third as a lower inferred rear
    wing rather than tall main mass. Porch/steps project ~1m west of footprint as in photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001805.py
model_file: models/montana/gallatin/models-by-gers/0d028abf-1dc0-48f5-bfea-c018d8b26a82.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.02995748333335
  lat: 45.68233025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000006000000b813364de9c15bc0bca13a6755d7464000daa040e9c15bc06dca709758d74640e6a26b70ecc15bc04a7ec4af58d74640abfde77aecc15bc0e0d3410356d74640db25602aecc15bc0da160a7d55d74640b813364de9c15bc0bca13a6755d74640
  bbox:
  - -111.0300586
  - 45.6822938
  - -111.0298616
  - 45.682394
  index_anchor_offset_m: 2.38
---

# 87001805 — Busch House

224 N. Church, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `0d028abf-1dc0-48f5-bfea-c018d8b26a82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001805.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, one-and-one-half story, single family residence has a irregular plan with a shed-roofed front porch next to a large half-hexagonal bay projection
- three-bay facade is asymmetrical and consists of an offset front entrance with two-over-two double-hung windows, a small fixed stain glass window, and a cottage window in the center of the bay, which features a stained glass transom
- frame construction is finished in brick veneer and rests on a cut stone foundation
- gablehipped combination roof is covered with asphalt shingles and features dormers and an interior rear brick chimney
- axis of the main roof is perpendicular to the street

## Footprint mismatch

Moderate: OSM footprint 15.3m E-W x 11.1m N-S is deep for the facade; west ~11m modeled as main block with half-hexagonal bay in the SW chamfer, east third as a lower inferred rear wing rather than tall main mass. Porch/steps project ~1m west of footprint as in photo.

## Gaps

- Only one nomination photo (west facade, looking E); side/rear fenestration inferred 2-over-2 rhythm.
- East third of footprint modeled as lower rear wing; its actual form is unseen in nomination materials.
- Heights by photo proportion (eave 3.55, ridge 7.9, chimney 8.6); Overture ML height 5.28m is a roof-mean and manifest total 9.17m is superseded.
- Dormer count/placement: west dormer visible in photo; south/north dormers inferred from text plural.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
