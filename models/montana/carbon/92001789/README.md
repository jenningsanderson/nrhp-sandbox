---
nrhp_ref: '92001789'
nrhp_refs_all:
- '92001789'
name: Blewett, John, House
state: montana
county: Carbon
county_slug: carbon
city: Fromberg
address: 2411 E. River St.
gers_id: 29c8237a-17d4-4a8f-8452-33eb5528b4ae
status: finished
publishable: true
held_reason: null
lon: -108.90225405999999
lat: 45.39149444
eave_height_m: 6.3
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001789
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 4
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint plan fits house; Overture height 4.11m inconsistent with 2-story brick
    block in photos, overridden (see heightSource).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001789.py
model_file: models/montana/carbon/models-by-gers/29c8237a-17d4-4a8f-8452-33eb5528b4ae.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.90225405999999
  lat: 45.39149444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000008d87ad8fbd395bc0d90352071eb24640621635f3bf395bc068be39121eb24640fdf103fcbf395bc04c6f7f2e1ab2464028637c98bd395bc0bdb497231ab246408d87ad8fbd395bc0d90352071eb24640
  bbox:
  - -108.9023428
  - 45.3914227
  - -108.9021949
  - 45.3915427
  index_anchor_offset_m: 9.9
---

# 92001789 — Blewett, John, House

2411 E. River St., Fromberg, Carbon County, Montana.

Status **finished**. GERS `29c8237a-17d4-4a8f-8452-33eb5528b4ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001789.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint plan fits house; Overture height 4.11m inconsistent with 2-story brick block in photos, overridden (see heightSource).

## Gaps

- Combination gable/hip roof approximated: main hip + E/W cross-gables; south offset gable and exposed rafter/purlin tails not modelled
- 1950s porch infill glazing shown as plain glass band (mullions omitted); removed balcony not restored (1988 state modelled)
- SE enclosed inset porch not separately massed; brick colour from B/W photos

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001789 John Blewett House — manual review**

Sources: nomination Text (read, S7/description) + Photos pp.1,3,5 (NW/N/W) (viewed). Script `pipeline/manual/92001789.py`; renders render1, render2.

Render1: hip fan roof bloated, cross-gable cheek masses protruded, porch slab thick, chimney detached. Render2/3 (az150, north): planar hip, shrunken offset cross-gables, wrap porch with brick rail/Tuscan columns/steps visible, sandstone foundation. Remaining: south offset gable, rafter tails, 1950s porch infill simplified; upper north windows partly under eave in render.

Note: shared render() is a painter's-sort preview; occasional triangle interleaving (window trim, sign panels) is a preview artifact, glTF geometry is depth-tested in viewers. Gaps/footprintMismatch/heights recorded in model metadata.json.

### Independent review 2026-12-24 — verdict: fixed

Render3 (az150, north) vs Photos pp.1,3. Largest: wide north brick gable missing and tracery window floating on hip slope; E/W cross-gables protruded ~1.7m beyond walls as slabs. Fixed north gable triangle+slopes, tracery in gable, cross-gables inset, 2 upper north windows, 1950s porch infill glazing (1988 state), entry centred on steps. Remaining: south offset gable, rafter tails, infill mullions. Overture 4.11m rejection verified (below 2-story eave 6.3m); total 9.6m glTF-verified.
