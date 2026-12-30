---
nrhp_ref: '80003346'
nrhp_refs_all:
- '80003346'
name: Jefferson Methodist Church
state: oregon
county: Marion
county_slug: marion
city: Jefferson
address: 310 and 342 N. 2nd St.
gers_id: 5724550c-b54a-42fa-80c5-7dcb86016c62
status: held
publishable: false
held_reason: HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one
  gable volume cannot represent both
lon: -123.0105728
lat: 44.7199889
eave_height_m: 5.2
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003346
quality:
  verdict: held
  held_reason: HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one
    gable volume cannot represent both
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on
    lot; one gable volume cannot represent both
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 408m2/25x24m merges church (34x50ft=158m2)
    with 1891 parsonage on lot; one gable volume cannot represent both | Verdict: held confirmed. Section
    7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/80003346.py
model_file: models/oregon/marion/models-by-gers/5724550c-b54a-42fa-80c5-7dcb86016c62.gltf
index: models/oregon/marion/index.yaml
---

# 80003346 — Jefferson Methodist Church

310 and 342 N. 2nd St., Jefferson, Marion County, Oregon.

Status **held** — held: HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both. GERS `5724550c-b54a-42fa-80c5-7dcb86016c62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003346 — Jefferson Methodist Church, Jefferson**

Verdict: held — HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1871 Classic Revival meeting house 34x50ft clapboard gable eaves17ft ridge33ft,E front central double door Tuscan surround fanlight,octagonal louvered belfry,4 tall side windows
Model: eave 5.2 m, total 10.1 m; GERS 5724550c-b54a-42fa-80c5-7dcb86016c62; Overture footprint area 411 m2, queue height 5.559001445770264, floors None, match score 55.0. Bespoke features in script: tower_corner(b,FRONT,1,2.2,7.6,2.4,octagon=True);pediment_front(b,FRONT,EAVE,TOTAL,0.7,0.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003346.py; models/oregon/by-gers/5724550c-b54a-42fa-80c5-7dcb86016c62/model.gltf; models/oregon/by-gers/5724550c-b54a-42fa-80c5-7dcb86016c62/metadata.json; render1; render2; 80003346-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (church+parsonage merged); corner turret replaced by octagonal belfry cupola centred on front ridge end per Section 7/photo. Script pipeline/manual/80003346.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 408m2/25x24m merges church (34x50ft=158m2) with 1891 parsonage on lot; one gable volume cannot represent both
