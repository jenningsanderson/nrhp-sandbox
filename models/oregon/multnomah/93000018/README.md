---
nrhp_ref: '93000018'
nrhp_refs_all:
- '93000018'
name: Portland Cordage Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1313 NW. Marshall St.
gers_id: 501f7bee-eb75-428f-bbe0-db27402e0847
status: held
publishable: false
held_reason: HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume
  misrepresents complex
lon: -122.6846791
lat: 45.5311282
eave_height_m: 10.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000018
quality:
  verdict: held
  held_reason: HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume
    misrepresents complex
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform
    volume misrepresents complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1352m2 merges ~6 cordage buildings of
    varying heights/periods; uniform volume misrepresents complex | Verdict: held confirmed. Section 7
    re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/93000018.py
model_file: models/oregon/multnomah/models-by-gers/501f7bee-eb75-428f-bbe0-db27402e0847.gltf
index: models/oregon/multnomah/index.yaml
---

# 93000018 — Portland Cordage Company Building

1313 NW. Marshall St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex. GERS `501f7bee-eb75-428f-bbe0-db27402e0847`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000018.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000018 — Portland Cordage Company Building, Portland**

Verdict: held — HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: Industrial-Italianate red brick complex ~6 buildings varying heights full 200x200ft block,segmental windows,parapet gable ends,photo S/N factory elevations
Model: eave 10.5 m, total 12.5 m; GERS 501f7bee-eb75-428f-bbe0-db27402e0847; Overture footprint area 1361 m2, queue height None, floors 3, match score 80.0. Bespoke features in script: crests(b,FRONT,EAVE,7);band(b,3.4,3.65,'trim',0.09)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/93000018.py; models/oregon/by-gers/501f7bee-eb75-428f-bbe0-db27402e0847/model.gltf; models/oregon/by-gers/501f7bee-eb75-428f-bbe0-db27402e0847/metadata.json; render1; render2; 93000018-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (~6 buildings merged); parapet gable pediment and segmental-arch factory windows added. Script pipeline/manual/93000018.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 1352m2 merges ~6 cordage buildings of varying heights/periods; uniform volume misrepresents complex
