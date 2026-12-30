---
nrhp_ref: '12000877'
nrhp_refs_all:
- '12000877'
name: Roehr, Osco C., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 128 North Shore Cir.
gers_id: c34d6316-9935-4a30-9aae-a5650f0d7762
status: finished
publishable: true
held_reason: null
lon: -122.67304631818182
lat: 45.41457582727273
eave_height_m: 4.2
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000877.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000877.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000877
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000877.py
model_file: models/oregon/clackamas/models-by-gers/c34d6316-9935-4a30-9aae-a5650f0d7762.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.67304631818182
  lat: 45.41457582727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008ca8e4f711ab5ec0f641960513b546404e98309a15ab5ec0fd32182312b54640ef1cca5015ab5ec04b1e4fcb0fb5464043f34aa313ab5ec0ce2a7d3210b546401458a59913ab5ec0390f82e90fb54640a9a44e4013ab5ec0578451ff0fb546406de8c13813ab5ec0f81ff4c70fb54640eb515d6512ab5ec00486f6fb0fb546402c2ae27412ab5ec0b644d37e10b546402d2d7eae11ab5ec06fac7aaf10b546408ca8e4f711ab5ec0f641960513b54640
  bbox:
  - -122.6731935
  - 45.4145441
  - -122.6729542
  - 45.414643
  index_anchor_offset_m: 2.94
---

# 12000877 — Roehr, Osco C., House

128 North Shore Cir., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `c34d6316-9935-4a30-9aae-a5650f0d7762`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000877.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000877 — Roehr, Osco C., House (Lake Oswego)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1931 English Cottage 1.5-story rectilinear, steep side-gable wood-shake roof, painted brick + wide wood lap siding (white in photos), 2 shed dormers, 2 brick chimneys, 6/8-pane casements, 1990 east addition; embedded photos south/lake + gable end

Model: bespoke `pipeline/manual/12000877.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 151 m2, GERS `c34d6316-9935-4a30-9aae-a5650f0d7762`).
Eave 4.2 m, total 7.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
roof pitch/dormers understated; steepened total height and enlarged shed dormers. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/12000877.py`; packet `models/oregon/by-gers/c34d6316-9935-4a30-9aae-a5650f0d7762/model.gltf` +
`metadata.json` (92626 bytes, sha256 5d844f78dd20…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000877-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF placeholder), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south lake facade (render2 showed rear); shed dormers moved off ridge onto south slope and widened, brick chimneys raised, undocumented front bay removed.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
