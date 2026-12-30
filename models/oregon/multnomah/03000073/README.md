---
nrhp_ref: '03000073'
nrhp_refs_all:
- '03000073'
name: Martin, George W. and Hannah,--John B. and Minnie Hosford House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2004 NE 9th Ave.
gers_id: 953438d0-deda-4086-a698-4d8d3178ff97
status: finished
publishable: true
held_reason: null
lon: -122.6563008
lat: 45.5370274
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000073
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
source_script: pipeline/manual/03000073.py
model_file: models/oregon/multnomah/models-by-gers/953438d0-deda-4086-a698-4d8d3178ff97.gltf
index: models/oregon/multnomah/index.yaml
---

# 03000073 — Martin, George W. and Hannah,--John B. and Minnie Hosford House

2004 NE 9th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `953438d0-deda-4086-a698-4d8d3178ff97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000073 — Martin, George W. and Hannah,--John B. and Minnie Hosford House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1892 Queen Anne 2st rectangular 27x47ft +1st rear extension, front/south cut-away bays supporting decorative-shingle gables, drop-lap clapboard+shingles, brick daylight basement, porch balcony; photo twin front gables porch bay

Model: bespoke `pipeline/manual/03000073.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 174 m2, GERS `953438d0-deda-4086-a698-4d8d3178ff97`).
Eave 6.6 m, total 10.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/03000073.py`; packet `models/oregon/by-gers/953438d0-deda-4086-a698-4d8d3178ff97/model.gltf` +
`metadata.json` (107484 bytes, sha256 c20b3c2dc551…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/03000073-Text.pdf), nomination photos viewed (conflation/oregon/cache/03000073-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: second front gable and porch balcony added (twin-gable photo), bay glass reduced, chimney seated on roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
