---
nrhp_ref: '13000396'
nrhp_refs_all:
- '13000396'
name: Moser, Joseph Henry, Barn
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 507 S. 3rd St.
gers_id: 17111cc5-19dd-4314-8e9f-cc2a55ec52f1
status: finished
publishable: true
held_reason: null
lon: -122.77734436
lat: 45.00339158
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000396.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000396.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000396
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
source_script: pipeline/manual/13000396.py
model_file: models/oregon/marion/models-by-gers/17111cc5-19dd-4314-8e9f-cc2a55ec52f1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.77734436
  lat: 45.00339158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002c595f6ec1b15ec0c1c018366f804640507a956bc0b15ec0fe6e70d86c80464028bfa0e0bdb15ec0095971056f804640cefdd5e3beb15ec0ccaa1963718046402c595f6ec1b15ec0c1c018366f804640
  bbox:
  - -122.7774311
  - 45.0033217
  - -122.7772142
  - 45.0034603
  index_anchor_offset_m: 1.71
---

# 13000396 — Moser, Joseph Henry, Barn

507 S. 3rd St., Silverton, Marion County, Oregon.

Status **finished**. GERS `17111cc5-19dd-4314-8e9f-cc2a55ec52f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000396.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000396 — Moser, Joseph Henry, Barn (Silverton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1910 Moser front-gabled balloon-frame 3-level bank barn 54x32ft, corrugated metal roof horizontal Dutch-lap siding, stone retaining/stacked foundation, N+S shed additions, E hayloft pentagon door in gable peak + level doors; photo red gable end hayloft opening

Model: bespoke `pipeline/manual/13000396.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 134 m2, GERS `17111cc5-19dd-4314-8e9f-cc2a55ec52f1`).
Eave 5.6 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
south shed-roof addition mass; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/13000396.py`; packet `models/oregon/by-gers/17111cc5-19dd-4314-8e9f-cc2a55ec52f1/model.gltf` +
`metadata.json` (84578 bytes, sha256 378dc049ad30…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/13000396-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: hayloft opening reduced to pentagon-door scale, ground door narrowed, shed-addition eave line added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
