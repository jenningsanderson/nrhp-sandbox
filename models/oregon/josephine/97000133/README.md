---
nrhp_ref: '97000133'
nrhp_refs_all:
- '97000133'
name: Hotel Josephine Annex
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 118 N.W. E St.
gers_id: b92ebc80-ef31-46a7-8430-ad34723a62e2
status: held
publishable: false
held_reason: HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent
  hotel site/neighbours, wrong footprint for annex alone
lon: -123.3261756
lat: 42.4418409
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000133
quality:
  verdict: held
  held_reason: HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent
    hotel site/neighbours, wrong footprint for annex alone
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges
    parent hotel site/neighbours, wrong footprint for annex alone
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 1195m2/69x34m far exceeds annex 30x100ft
    incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone | Verdict:
    held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against
    photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/97000133.py
model_file: models/oregon/josephine/models-by-gers/b92ebc80-ef31-46a7-8430-ad34723a62e2.gltf
index: models/oregon/josephine/index.yaml
---

# 97000133 — Hotel Josephine Annex

118 N.W. E St., Grants Pass, Josephine County, Oregon.

Status **held** — held: HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone. GERS `b92ebc80-ef31-46a7-8430-ad34723a62e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000133 — Hotel Josephine Annex, Grants Pass**

Verdict: held — HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st brick Commercial flat roof straight parapet 30x75ft+25ft rear,S facade 2 bays strip pilasters corbel chain,segmental storefronts,2nd oriel bays photo
Model: eave 7.6 m, total 8.4 m; GERS b92ebc80-ef31-46a7-8430-ad34723a62e2; Overture footprint area 1202 m2, queue height 5.498422145843506, floors None, match score 55.0. Bespoke features in script: awning_front(b,FRONT,3.4,0.9,1.6);bay_front(b,FRONT,2,EAVE,0.3,3.0);crests(b,FRONT,EAVE,4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000133.py; models/oregon/by-gers/b92ebc80-ef31-46a7-8430-ad34723a62e2/model.gltf; models/oregon/by-gers/b92ebc80-ef31-46a7-8430-ad34723a62e2/metadata.json; render1; render2; 97000133-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (footprint far exceeds 30x100ft annex); second polygonal oriel bay and segmental-arch openings added. Script pipeline/manual/97000133.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 1195m2/69x34m far exceeds annex 30x100ft incl rear addition; merges parent hotel site/neighbours, wrong footprint for annex alone
