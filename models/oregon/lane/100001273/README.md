---
nrhp_ref: '100001273'
nrhp_refs_all:
- '100001273'
name: Clearwater, Jacob, House
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 1656 Clearwater Ln.
gers_id: d80a003d-1ecb-4e75-97b3-3d19fb6936fd
status: finished
publishable: true
held_reason: null
lon: -122.95120127999999
lat: 44.026379739999996
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001273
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
source_script: pipeline/manual/100001273.py
model_file: models/oregon/lane/models-by-gers/d80a003d-1ecb-4e75-97b3-3d19fb6936fd.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -122.95120127999999
  lat: 44.026379739999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001c12adcbdfbc5ec021b2a3cc610346404bec3598e1bc5ec0dabd26b561034640f8d6d182e1bc5ec0702d49545e034640c9fc48b6dfbc5ec0b821c66b5e0346401c12adcbdfbc5ec021b2a3cc61034640
  bbox:
  - -122.9512692
  - 44.0263162
  - -122.9511543
  - 44.0264221
  index_anchor_offset_m: 1.43
---

# 100001273 — Clearwater, Jacob, House

1656 Clearwater Ln., Springfield, Lane County, Oregon.

Status **finished**. GERS `d80a003d-1ecb-4e75-97b3-3d19fb6936fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001273.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100001273 — Clearwater, Jacob, House (Springfield)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c1874 Gothic Revival box-frame farmhouse 1/1.5st L-plan, steep cross-gable composition roof moderate eaves plain frieze, lapped siding stone foundation, rebuilt front porch; photo white north facade picket fence + water tower separate

Model: bespoke `pipeline/manual/100001273.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 101 m2, GERS `d80a003d-1ecb-4e75-97b3-3d19fb6936fd`).
Eave 4.8 m, total 8.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney at cross-gable junction; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/100001273.py`; packet `models/oregon/by-gers/d80a003d-1ecb-4e75-97b3-3d19fb6936fd/model.gltf` +
`metadata.json` (84363 bytes, sha256 ccdb59a1c882…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/100001273-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: floating detached chimney moved onto ridge, porch narrowed/offset to photo, cross-gable offset to north facade composition. Regenerated bespoke script (no procedural generator), render3 saved: render3.
