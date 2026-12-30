---
nrhp_ref: '99001714'
nrhp_refs_all:
- '99001714'
name: Emerson Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5310 n. Williams Ave.
gers_id: aad94679-9fbb-4b0c-a9fc-fd1fea0eed89
status: finished
publishable: true
held_reason: null
lon: -122.6666133
lat: 45.561864
eave_height_m: 9.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001714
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
source_script: pipeline/manual/99001714.py
model_file: models/oregon/multnomah/models-by-gers/aad94679-9fbb-4b0c-a9fc-fd1fea0eed89.gltf
index: models/oregon/multnomah/index.yaml
---

# 99001714 — Emerson Apartments

5310 n. Williams Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `aad94679-9fbb-4b0c-a9fc-fd1fea0eed89`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99001714.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99001714 — Emerson Apartments, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st I-plan masonry brick patterns Commercial,fire escapes/balconies W front,regular sash,flat roof parapet,photo front/north+rear court
Model: eave 9.6 m, total 10.4 m; GERS aad94679-9fbb-4b0c-a9fc-fd1fea0eed89; Overture footprint area 577 m2, queue height 8.802359580993652, floors None, match score 79.9. Bespoke features in script: # 3st I-plan masonry brick patterns Commercial,fire escapes/balconies W front,regular sash,flat roof parapet,photo front/north+rear court; balconies_front(b,FRONT,3,EAVE,3);crests(b,FRONT,EAVE,5);band(b,3.2,3.45,'trim',0.09); finish(b,EAVE,TOTAL,['3st I-plan masonry brick patterns Commercial,fire escapes/balconies W front,regular sash,flat roof parapet,photo front/north+rear court','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 270'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/99001714.py; models/oregon/by-gers/aad94679-9fbb-4b0c-a9fc-fd1fea0eed89/model.gltf; models/oregon/by-gers/aad94679-9fbb-4b0c-a9fc-fd1fea0eed89/metadata.json; render1; render2; 99001714-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: cornice band and denser fire-escape balconies added; sash enlarged. Script pipeline/manual/99001714.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
