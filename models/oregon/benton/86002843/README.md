---
nrhp_ref: '86002843'
nrhp_refs_all:
- '86002843'
name: Schuster, Charles L., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 228 N.W. Twenty-eighth
gers_id: 95e82ad7-32a7-4960-ac78-c7e5de2716a7
status: finished
publishable: true
held_reason: null
lon: -123.28287504444444
lat: 44.570298844444444
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002843
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002843.py
model_file: models/oregon/benton/models-by-gers/95e82ad7-32a7-4960-ac78-c7e5de2716a7.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.28287504444444
  lat: 44.570298844444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a05c099318d25ec0017c0107fe484640cadbb69418d25ec0a039460d01494640ec1bf3951bd25ec04d3beb0901494640ec1bf3951bd25ec01299034e004946409862b3c81bd25ec07dd92c4d00494640ce0248c81bd25ec0a7727f9aff484640c29c45941bd25ec0a7727f9aff4846402ddd6e931bd25ec0ae7da603fe484640a05c099318d25ec0017c0107fe484640
  bbox:
  - -123.2829458
  - 44.5702519
  - -123.2827499
  - 44.5703446
  index_anchor_offset_m: 3.63
---

# 86002843 — Schuster, Charles L., House

228 N.W. Twenty-eighth, Corvallis, Benton County, Oregon.

Status **finished**. GERS `95e82ad7-32a7-4960-ac78-c7e5de2716a7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002843 — Schuster, Charles L., House (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1913 Craftsman bungalow 1.5-story frame, low double-pitched roof, shed dormers front/back with 4 windows, full-width 8ft front porch under main roof, tapered columns, south bay, shingle/weatherboard water skirt; photo east front

Model: bespoke `pipeline/manual/86002843.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 152 m2, GERS `95e82ad7-32a7-4960-ac78-c7e5de2716a7`).
Eave 3.6 m, total 5.9 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch roof/columns too light; widened porch and dormer. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86002843.py`; packet `models/oregon/by-gers/95e82ad7-32a7-4960-ac78-c7e5de2716a7/model.gltf` +
`metadata.json` (94846 bytes, sha256 631533e12272…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/86002843-Text.pdf), nomination photos viewed (86002843-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: roof ridge rotated to N-S so shed dormer slope faces east front as in photo; wide shed dormer replaces two ridge dormers, bay moved east front->south elevation, porch widened to full-width 8ft-deep documented porch.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
