---
nrhp_ref: '91000142'
nrhp_refs_all:
- '91000142'
name: Becker, Christine, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1331 NW. 25th Ave.
gers_id: 30439328-f04e-4e13-8b86-02bcd78f0d40
status: finished
publishable: true
held_reason: null
lon: -122.7030455
lat: 45.532392
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000142
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000142.py
model_file: models/oregon/multnomah/models-by-gers/30439328-f04e-4e13-8b86-02bcd78f0d40.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000142 — Becker, Christine, House

1331 NW. 25th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `30439328-f04e-4e13-8b86-02bcd78f0d40`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000142.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000142 — Becker, Christine, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Colonial Revival weatherboard side gambrel roof enclosing front porch massive columns,symmetrical E facade,dormers,tall brick chimney,photo NE/E porch
Model: eave 6.6 m, total 9.8 m; GERS 30439328-f04e-4e13-8b86-02bcd78f0d40; Overture footprint area 218 m2, queue height 6.8, floors 2, match score 79.9. Bespoke features in script: columns_front(b,FRONT,4,3.4,2.0,0.72);dormers_front(b,FRONT,3,EAVE,TOTAL);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000142.py; models/oregon/by-gers/30439328-f04e-4e13-8b86-02bcd78f0d40/model.gltf; models/oregon/by-gers/30439328-f04e-4e13-8b86-02bcd78f0d40/metadata.json; render1; render2; 91000142-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: side gambrel approximated by gable (was hip), full-width porch under gambrel and taller chimney added. Script pipeline/manual/91000142.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
