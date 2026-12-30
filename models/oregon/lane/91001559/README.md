---
nrhp_ref: '91001559'
nrhp_refs_all:
- '91001559'
name: Methodist Episcopal Church of Goshen
state: oregon
county: Lane
county_slug: lane
city: Goshen
address: 85896 First St.
gers_id: f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13
status: finished
publishable: true
held_reason: null
lon: -123.01165347999999
lat: 43.995685800000004
eave_height_m: 4.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001559
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: rose window added to east gable (Sec7: rose in each gable
    end), enclosed porch retained, azimuth to east front'
sculpt: sculpt.py
source_script: pipeline/manual/91001559.py
model_file: models/oregon/lane/models-by-gers/f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.01165347999999
  lat: 43.995685800000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000009fce1e7bfc05ec08396bf8c73ff4540c21e6ee2bfc05ec06741cd3571ff45407b33c577bdc05ec08bbb8b4171ff4540c310397dbdc05ec0a7107e9873ff454009fce1e7bfc05ec08396bf8c73ff4540
  bbox:
  - -123.011713
  - 43.9956424
  - -123.0115642
  - 43.9957152
  index_anchor_offset_m: 1.42
---

# 91001559 — Methodist Episcopal Church of Goshen

85896 First St., Goshen, Lane County, Oregon.

Status **finished**. GERS `f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001559.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: rose window added to east gable (Sec7: rose in each gable end), enclosed porch retained, azimuth to east front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001559 — Methodist Episcopal Church of Goshen (Goshen)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Late Gothic T-plan church weatherboard, steep intersecting gables composition shingle, lancets every elevation rose window each gable end, enclosed east porch at wing intersection, brick/shingle basement; photo east

Model: bespoke `pipeline/manual/91001559.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 94 m2, GERS `f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13`).
Eave 4.8 m, total/ridge 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=3.2,h0=4.6,h=9.0). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91001559.py`; packet `models/oregon/by-gers/f60ffb0c-78ce-4a9b-86b4-39ad0df9ab13/model.gltf` +
`metadata.json` (114132 bytes, sha256 fe19c763c1a0…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: rose window added to east gable (Sec7: rose in each gable end), enclosed porch retained, azimuth to east front.

Render3: render3. Verdict: publishable.
