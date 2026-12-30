---
nrhp_ref: '90000279'
nrhp_refs_all:
- '90000279'
name: Bowne, Walter, House
state: oregon
county: Jackson
county_slug: jackson
city: Jacksonville
address: 1845 Old Stage Rd.
gers_id: b9f37caa-a7ad-42f6-b01b-385fa35fad63
status: finished
publishable: true
held_reason: null
lon: -122.9529038
lat: 42.3430836
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000279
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
source_script: pipeline/manual/90000279.py
model_file: models/oregon/jackson/models-by-gers/b9f37caa-a7ad-42f6-b01b-385fa35fad63.gltf
index: models/oregon/jackson/index.yaml
---

# 90000279 — Bowne, Walter, House

1845 Old Stage Rd., Jacksonville, Jackson County, Oregon.

Status **finished**. GERS `b9f37caa-a7ad-42f6-b01b-385fa35fad63`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000279.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000279 — Bowne, Walter, House, Jacksonville**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Georgian Colonial Revival main block 1.5st N/S wings porches,granite foundation,gable ridge parallel E facade modillion cornice central classical portico,pedimented dormers,photo distant E/sunroom
Model: eave 7.0 m, total 10.4 m; GERS b9f37caa-a7ad-42f6-b01b-385fa35fad63; Overture footprint area 331 m2, queue height 6.894952774047852, floors None, match score 79.5. Bespoke features in script: # 2st Georgian Colonial Revival main block 1.5st N/S wings porches,granite foundation,gable ridge parallel E facade modillion cornice central classical portico,pedimented dormers,photo distant E/sunroom; columns_front(b,FRONT,4,5.8,1.9,0.36);pediment_front(b,FRONT,EAVE,TOTAL,0.4,0.6);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,2,TOTAL); finish(b,EAVE,TOTAL,['2st Georgian Colonial Revival main block 1.5st N/S wings porches,granite foundation,gable ridge parallel E facade modillion cornice central classical portico,pedimented dormers,photo distant E/sunroom','Queue Overture footprint/GERS roots model; front edge by nomination compass/photo azimuth 90'],['Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred','Colours from nomination materials; B&W photos do not document paint colour'],materials=None,held=False,held_reason=None,mismatch=None,az=(AZ-55)%360,height_note='Eave/total from nomination stories/form checked vs Overture height; see evidence')
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90000279.py; models/oregon/by-gers/b9f37caa-a7ad-42f6-b01b-385fa35fad63/model.gltf; models/oregon/by-gers/b9f37caa-a7ad-42f6-b01b-385fa35fad63/metadata.json; render1; render2; 90000279-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: classical portico columns taller/deeper/wider, pediment widened, third pedimented dormer. Script pipeline/manual/90000279.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
