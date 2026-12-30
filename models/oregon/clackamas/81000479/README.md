---
nrhp_ref: '81000479'
nrhp_refs_all:
- '81000479'
name: Jackson, C. S. "Sam", Log House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 14999 S. Springwater Rd.
gers_id: 93ab535e-3cda-4e1d-92ac-e8644a178e85
status: finished
publishable: true
held_reason: null
lon: -122.49404583636364
lat: 45.38863484545455
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000479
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
source_script: pipeline/manual/81000479.py
model_file: models/oregon/clackamas/models-by-gers/93ab535e-3cda-4e1d-92ac-e8644a178e85.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.49404583636364
  lat: 45.38863484545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000988a8d799d9f5ec08c362273c0b14640d3461a819d9f5ec0cd0b0b49c1b14640a848cf3ea09f5ec03e23111ac1b14640ccab8438a09f5ec04442a55bc0b146404fa1a98da09f5ec03205c655c0b146404f5c8e57a09f5ec0d0e16b19bab146409e8f7c6f9d9f5ec01e09ea4abab1464050c422869d9f5ec093bd4ae3bcb14640d3a5da029d9f5ec06439aeebbcb146408cf678219d9f5ec09e730179c0b14640988a8d799d9f5ec08c362273c0b14640
  bbox:
  - -122.4941744
  - 45.3884918
  - -122.4939582
  - 45.3887111
  index_anchor_offset_m: 1.69
---

# 81000479 — Jackson, C. S. "Sam", Log House

14999 S. Springwater Rd., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `93ab535e-3cda-4e1d-92ac-e8644a178e85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000479.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000479 — Jackson, C. S. "Sam", Log House (Oregon City)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1915 Alder Lea Adirondack Rustic 2st log house 35ft high full stone/cement basement, split-log walls inside/out, shake gable roof log ceiling, 444sqft log-column porch Dutch-door front, 25ft stone fireplace, exterior balcony decks, multi-pane windows; photo log walls deep porch decks

Model: bespoke `pipeline/manual/81000479.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 357 m2, GERS `93ab535e-3cda-4e1d-92ac-e8644a178e85`).
Eave 7.0 m, total 10.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
massive stone fireplace chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000479.py`; packet `models/oregon/by-gers/93ab535e-3cda-4e1d-92ac-e8644a178e85/model.gltf` +
`metadata.json` (149934 bytes, sha256 5d4f93a1725a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/81000479-Text.pdf), nomination photos viewed (conflation/oregon/cache/81000479-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: log wall darkened, porch deepened/widened to 444sqft log porch, log course and stone chimney enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
