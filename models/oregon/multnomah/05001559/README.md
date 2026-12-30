---
nrhp_ref: 05001559
nrhp_refs_all:
- 05001559
name: Ruby, Alfred C. and Nettie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 211 NE 39th Ave.
gers_id: 81e202c9-9ad2-456b-a93b-dca305781b30
status: finished
publishable: true
held_reason: null
lon: -122.6233898
lat: 45.5252076
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001559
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
source_script: pipeline/manual/05001559.py
model_file: models/oregon/multnomah/models-by-gers/81e202c9-9ad2-456b-a93b-dca305781b30.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001559 — Ruby, Alfred C. and Nettie, House

211 NE 39th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `81e202c9-9ad2-456b-a93b-dca305781b30`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001559.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001559 — Ruby, Alfred C. and Nettie, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1926-27 Ruby Tudor Revival 2-story brick 1st/stucco 2nd half-timber, mock-thatch rolled-eave roof, 2-story circular stucco entry turret conical roof balcony gargoyles, leaded metal casements Tudor arches, south dormer+1-story sun porch gable; photos front/side

Model: bespoke `pipeline/manual/05001559.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 248 m2, GERS `81e202c9-9ad2-456b-a93b-dca305781b30`).
Eave 6.8 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
turret cone underscaled; enlarged turret. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05001559.py`; packet `models/oregon/by-gers/81e202c9-9ad2-456b-a93b-dca305781b30/model.gltf` +
`metadata.json` (147552 bytes, sha256 28379a4fe101…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/05001559-Text.pdf), nomination photos viewed (05001559-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: entry turret raised/projected so conical roof clears mock-thatch hip, brick first-story band added under stucco upper, dormer moved to south slope.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
