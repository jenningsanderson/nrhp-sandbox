---
nrhp_ref: '84002946'
nrhp_refs_all:
- '84002946'
name: Astoria Fire House No. 2
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 2968 Marine Dr.
gers_id: e469ae10-b8ae-4269-ac97-5d5c926285c8
status: finished
publishable: true
held_reason: null
lon: -123.81116483333332
lat: 46.19044778888889
eave_height_m: 12.6
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002946.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002946.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002946
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84002946.py
model_file: models/oregon/clatsop/models-by-gers/e469ae10-b8ae-4269-ac97-5d5c926285c8.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.81116483333332
  lat: 46.19044778888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000005fcbd01de9f35ec0b80721205f18474095719d90e7f35ec03a56ce8360184740419b1c3ee9f35ec06e8b321b641847400bf54fcbeaf35ec0eb3c85b76218474076a8a624ebf35ec0e51df17563184740a47f93b7edf35ec09944622761184740d53a1680ebf35ec0e921646a5c184740a76329ede8f35ec0a03b1cb85e1847405fcbd01de9f35ec0b80721205f184740
  bbox:
  - -123.8113841
  - 46.1903203
  - -123.8110086
  - 46.190555
  index_anchor_offset_m: 3.82
---

# 84002946 — Astoria Fire House No. 2

2968 Marine Dr., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `e469ae10-b8ae-4269-ac97-5d5c926285c8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002946.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002946 — Astoria Fire House No. 2 (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1896 solid-brick brewery/fire house, main 42.5x59.5ft 43.5ft to parapet, flat roof, sheet-metal cornice, square-inset parapet, arched 11ft garage doorways with brick keys + centre door S, 6/6 sash, 1st brick-front wing E; photo S front two arched bays + wing

Model: bespoke `pipeline/manual/84002946.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 403 m2, GERS `e469ae10-b8ae-4269-ac97-5d5c926285c8`).
Eave 12.6 m, total 13.3 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
stringcourse between upper floors from photo; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84002946.py`; packet `models/oregon/by-gers/e469ae10-b8ae-4269-ac97-5d5c926285c8/model.gltf` +
`metadata.json` (256278 bytes, sha256 247b98dfdb5b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/84002946-Text.pdf), nomination photos viewed (conflation/oregon/cache/84002946-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: garage arches reduced to photo scale, centre door and sign panel added; 1-storey east wing remains same-height in footprint extrusion (labelled gap). Regenerated bespoke script (no procedural generator), render3 saved: render3.
