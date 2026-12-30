---
nrhp_ref: '96000997'
nrhp_refs_all:
- '96000997'
name: Auto Rest Garage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 925--935 10th Ave., SW
gers_id: 36efc27d-9179-43cb-8b33-14896c3fab53
status: held
publishable: false
held_reason: Footprint 436m2 15.8x~26m is one 50ft-frontage half of documented 100x90ft building (836m2,
  two halves); fragment only, needs rematch DEMOTED by reviewer
lon: -122.683431
lat: 45.5182391
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000997
quality:
  verdict: held
  held_reason: Footprint 436m2 15.8x~26m is one 50ft-frontage half of documented 100x90ft building (836m2,
    two halves); fragment only, needs rematch DEMOTED by reviewer
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/96000997.py
model_file: models/oregon/multnomah/models-by-gers/36efc27d-9179-43cb-8b33-14896c3fab53.gltf
index: models/oregon/multnomah/index.yaml
---

# 96000997 — Auto Rest Garage

925--935 10th Ave., SW, Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 436m2 15.8x~26m is one 50ft-frontage half of documented 100x90ft building (836m2, two halves); fragment only, needs rematch DEMOTED by reviewer. GERS `36efc27d-9179-43cb-8b33-14896c3fab53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000997.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000997 — Auto Rest Garage (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Auto Rest Garage 2-story wood frame red-brick veneer common bond, two near-identical halves, facade 2x3 bays pilasters, central sliding vehicle doors/display windows, sign panel between floors, 12-light windows groups of 3 upper, flat parapet raised center, bow-truss south/flat+skylights north; photos facade/east

Model: bespoke `pipeline/manual/96000997.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 436 m2, GERS `36efc27d-9179-43cb-8b33-14896c3fab53`).
Eave 7.6 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
sign band/vehicle bays too subtle; strengthened storefront and band. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96000997.py`; packet `models/oregon/by-gers/36efc27d-9179-43cb-8b33-14896c3fab53/model.gltf` +
`metadata.json` (129849 bytes, sha256 daec3133191a…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/96000997-Text.pdf), nomination photos viewed (96000997-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: DEMOTED publishable->held: footprint is one half of 100x90ft building; front corrected west rear->east 10th Ave facade, roof monitor slit removed, sign panel band between floors added.
- Status after review: held — Footprint 436m2 15.8x~26m is one 50ft-frontage half of documented 100x90ft building (836m2, two halves); fragment only, needs rematch DEMOTED by reviewer.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
