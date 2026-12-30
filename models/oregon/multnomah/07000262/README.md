---
nrhp_ref: '07000262'
nrhp_refs_all:
- '07000262'
name: Lane--Miles Standish Company Printing Plant
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1539 NW 19th Ave.
gers_id: 1fc921bb-8cb2-4eea-a7c5-095f3782a57e
status: finished
publishable: true
held_reason: null
lon: -122.6909591
lat: 45.534000772727275
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000262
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
source_script: pipeline/manual/07000262.py
model_file: models/oregon/multnomah/models-by-gers/1fc921bb-8cb2-4eea-a7c5-095f3782a57e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6909591
  lat: 45.534000772727275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000009ac5d5123cac5ec077f0b84d5dc44640db583fec3bac5ec03f24326255c446400bc6d2d13bac5ec05ad4ccff50c4464014b2f33636ac5ec048f3114251c446409174177236ac5ec0314a2b195bc446401484e11236ac5ec0bf8e49905bc4464079bf1b1c36ac5ec024c44b265dc446400e4e44bf36ac5ec023d8b8fe5dc44640016fdcbd37ac5ec077d613025ec44640a8f5c83038ac5ec00cdea1725dc446409ac5d5123cac5ec077f0b84d5dc44640
  bbox:
  - -122.6911666
  - 45.5337219
  - -122.6908004
  - 45.5341189
  index_anchor_offset_m: 6.83
---

# 07000262 — Lane--Miles Standish Company Printing Plant

1539 NW 19th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1fc921bb-8cb2-4eea-a7c5-095f3782a57e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000262.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000262 — Lane--Miles Standish Company Printing Plant (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1929 Lane-Miles Standish Castellated Gothic Revival printing plant 1st rectangle 88x136ft concrete, octagonal 2st office NE corner crenellated, clerestory roof, Gothic arched entrance/windows, berm steps; photo octagonal castellated corner tower

Model: bespoke `pipeline/manual/07000262.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 1135 m2, GERS `1fc921bb-8cb2-4eea-a7c5-095f3782a57e`).
Eave 5.8 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
castellated parapet band (crenellation simplified); also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/07000262.py`; packet `models/oregon/by-gers/1fc921bb-8cb2-4eea-a7c5-095f3782a57e/model.gltf` +
`metadata.json` (121246 bytes, sha256 81108698b19d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/07000262-Text.pdf), nomination photos viewed (conflation/oregon/cache/07000262-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: floating band ring above eave lowered to parapet band, wall whitened to photo concrete, octagonal tower narrowed/raised, Gothic entry heightened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
