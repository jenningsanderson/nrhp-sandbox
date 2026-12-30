---
nrhp_ref: '100012075'
nrhp_refs_all:
- '100012075'
name: Franklin School
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 820 1st Avenue SW
gers_id: ed681c7e-5c21-4cc6-8e48-80c00ed812ca
status: finished
publishable: true
held_reason: null
lon: -111.32660200000001
lat: 47.506588199999996
eave_height_m: 7.24
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012075
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR identity/footprint: Overture/OSM footprint is a single 23.5x20.2m rectangle
    = the 1910 north building only. The listed complex also includes the 1916 three-storey southern annex
    and 1938-39 PWA east/west wings joined by a hyphen; they have no matched footprint and are NOT modeled
    (flagged, not fabricated into this polygon).'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100012075.py
model_file: models/montana/cascade/models-by-gers/ed681c7e-5c21-4cc6-8e48-80c00ed812ca.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.32660200000001
  lat: 47.506588199999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000032fa1bfee4d45bc04f948444dac04740112bed1eead45bc01f10e84cdac04740112bed1eead45bc02e8eca4dd4c047401ab84d02e5d45bc05e126745d4c0474032fa1bfee4d45bc04f948444dac04740
  bbox:
  - -111.3267896
  - 47.506478
  - -111.3264766
  - 47.506662
  index_anchor_offset_m: 3.1
---

# 100012075 — Franklin School

820 1st Avenue SW, Great Falls, Cascade County, Montana.

Status **finished**. GERS `ed681c7e-5c21-4cc6-8e48-80c00ed812ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012075.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Comprised of two side-by-side brick buildings in northwest Great Falls
- build this Neoclassical Revival style school building in 1910
- a three-story southern annex
- The rusticated stone and buff brick addition faced Second Avenue Southwest

## Footprint mismatch

MAJOR identity/footprint: Overture/OSM footprint is a single 23.5x20.2m rectangle = the 1910 north building only. The listed complex also includes the 1916 three-storey southern annex and 1938-39 PWA east/west wings joined by a hyphen; they have no matched footprint and are NOT modeled (flagged, not fabricated into this polygon).

## Gaps

- NPS Text and Photos PDFs both return a 150x90 not-digitized placeholder PNG (1965 bytes) - no nomination text/photos via pdfhost; sculpted from Montana SHPO/Historic Montana text + photographs viewed, labelled as such
- 1916 annex + 1938 wings (half the listed complex) not modeled - no matched footprint
- Heights by photo proportion (basement + 2 tall floors, parapet 9.6m, centre 10.3m); Overture 7.24m rejected as underestimate
- Name tablet lettering not modeled (blank tablet)
- South/rear elevation and roof penthouse inferred; annex-facing side unseen
- Green metal cornice seen on annex in photo not applied to north building (photo shows stone cornice there)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
