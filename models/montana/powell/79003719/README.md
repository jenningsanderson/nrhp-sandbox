---
nrhp_ref: '79003719'
nrhp_refs_all:
- '79003719'
name: Bielenberg, Nick J., House
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 801 Milwaukee Ave.
gers_id: 7db25337-4554-4155-98b7-fa4f0b231126
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003719.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003719.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003719
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'True'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003719.py
model_file: models/montana/powell/models-by-gers/7db25337-4554-4155-98b7-fa4f0b231126.gltf
index: models/montana/powell/index.yaml
---

# 79003719 — Bielenberg, Nick J., House

801 Milwaukee Ave., Deer Lodge, Powell County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `7db25337-4554-4155-98b7-fa4f0b231126`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003719.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: 16.9x5.5m polygon too shallow for 10-room house + wraparound porch + octagonal bay; bay not modeled
- half-timbering represented by stucco trim color only
- brick garage (contributing) not matched footprint, not modeled
- dormer/front gable approximated with planar slopes; footprint held (see independentReview)

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003719 manual model review**

Photo looking SW vs render az0: brick bungalow, wraparound porch on brick piers, low cross-gable roof, front dormer 3-window band, 2 chimneys. Iter2 removed porch parapet-wall artifact + cross roof mess; iter3 dormer was ground-to-roof tower, fixed to stucco dormer box. GAP: FOOTPRINT MISMATCH 16.9x5.5m too shallow; octagonal bay + garage unmodeled.

Iterations: 3 (render1 -> render2, viewed vs nomination photos each time). Note: bowtie/hourglass window artifacts in PNG renders are the shared renderer's painter depth-sort on large wall triangles; glTF opening geometry is planar quads offset from wall.

### Independent review (2026-12-24, not sculptor) — verdict: HELD

Read nomination text cache (`conflation/batch2/cache/79003719-Text.pdf`), viewed nomination photos via pdftoppm, viewed render2, script and metadata; compared footprint/roof/stories/bays/features/material; fixed largest discrepancies in `pipeline/manual/79003719.py`, reran, viewed render3 (render3), iterated once more where render3 showed a defect.

Footprint: HELD - footprint cannot be whole house: axis-aligned 16.9x5.5m/93m2 strip vs 10-room 2-story bungalow + wraparound porch + octagonal/semi-octagonal bays; depth roughly half a plausible house, address evidence 215 Clagett St vs nomination 801 Milwaukee Ave, Microsoft ML only. Partial/wrong polygon; do not publish until rematched.

Fixes: eave lowered 5.4->4.55m so upper story reads in roof/dormer, not blank brick 2nd story; front dormer enlarged with gabled half-timber cap + 3-window band; porch roof/piers reduced; octagonal bay attempted then removed (read as slab); bay remains unmodeled.

Remaining: true depth/porch wrap/bays/garage unrecoverable from strip polygon.

Metadata: `independentReview` in models/montana/by-gers/7db25337-4554-4155-98b7-fa4f0b231126/metadata.json (held=true); model 38040 bytes, 221 triangles. Bowtie/painter artifacts in PNG are renderer depth-sort, not glTF geometry.
