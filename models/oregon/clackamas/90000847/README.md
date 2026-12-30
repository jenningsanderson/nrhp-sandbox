---
nrhp_ref: '90000847'
nrhp_refs_all:
- '90000847'
name: Bates, John M. and Elizabeth, House No. 2
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 16948 SW. Bryant Rd.
gers_id: d188dd2b-9433-4aed-905e-8243e66890ab
status: held
publishable: false
held_reason: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only,
  needs rematch
lon: -122.7229584
lat: 45.4033405
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000847
quality:
  verdict: held
  held_reason: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only,
    needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 60m2 9.1x6.5m vs butterfly-plan
    house+garages; fragment (garage portion) only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/90000847.py
model_file: models/oregon/clackamas/models-by-gers/d188dd2b-9433-4aed-905e-8243e66890ab.gltf
index: models/oregon/clackamas/index.yaml
---

# 90000847 — Bates, John M. and Elizabeth, House No. 2

16948 SW. Bryant Rd., Lake Oswego, Clackamas County, Oregon.

Status **held** — held: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch. GERS `d188dd2b-9433-4aed-905e-8243e66890ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000847.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000847 — Bates, John M. and Elizabeth, House No. 2 (Lake Oswego)**

Verdict: Held — footprint mismatch: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Bates House No.2 single-story modified butterfly plan Northwest Regional, low gable composition roof, red cedar siding natural, long 4-light windows, garages as thorax buffer to Bryant Rd, open garden porch far side; photos south garages/north-west house

Model: bespoke `pipeline/manual/90000847.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 60 m2, GERS `d188dd2b-9433-4aed-905e-8243e66890ab`).
Eave 3.4 m, total 5.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
garage doors/glazing underscaled; enlarged big doors. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000847.py`; packet `models/oregon/by-gers/d188dd2b-9433-4aed-905e-8243e66890ab/model.gltf` +
`metadata.json` (37665 bytes, sha256 dcbe0d620ee7…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/90000847-Text.pdf), nomination photos viewed (90000847-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south garage front; undocumented bay removed, garage doors retained; held confirmed (garage fragment only).
- Status after review: held — Footprint 60m2 9.1x6.5m vs butterfly-plan house+garages; fragment (garage portion) only, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
