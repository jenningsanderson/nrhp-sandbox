---
nrhp_ref: '79002148'
nrhp_refs_all:
- '79002148'
name: Hot Lake Resort
state: oregon
county: Union
county_slug: union
city: La Grande
address: SE of La Grande on OR 203
gers_id: 045acfb0-5b15-4988-9705-92445c47f870
status: held
publishable: false
held_reason: HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence;
  single-volume model would misrepresent plan
lon: -117.9585481
lat: 45.2433269
eave_height_m: 10.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002148
quality:
  verdict: held
  held_reason: HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence;
    single-volume model would misrepresent plan
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint fills U court
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint rectangle 2899m2 fills U courtyard and
    includes solarium/Georgian residence; single-volume model would misrepresent plan | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/79002148.py
model_file: models/oregon/union/models-by-gers/045acfb0-5b15-4988-9705-92445c47f870.gltf
index: models/oregon/union/index.yaml
---

# 79002148 — Hot Lake Resort

SE of La Grande on OR 203, La Grande, Union County, Oregon.

Status **held** — held: HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence; single-volume model would misrepresent plan. GERS `045acfb0-5b15-4988-9705-92445c47f870`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002148.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint fills U court

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Footprint mismatch: footprint fills U court

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence; single-volume model would misrepresent plan | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002148 — Hot Lake Resort, La Grande**

Verdict: held — HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence; single-volume model would misrepresent plan
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 3st U brick/concrete 216x148ft Free Classic hipped ribbed metal,bracket eaves,corner+central pavilions quoining,full-length 1st solarium paired columns small panes,2st portico 4 Tuscan cols,photo historic pre-1906 frame (not brick sanatorium)
Model: eave 10.5 m, total 13.5 m, 3 modelled floor(s), hip roof; GERS 045acfb0-5b15-4988-9705-92445c47f870; Overture footprint area 2899 m2, queue height 7.675942897796631, floors None, match score 96.6. Bespoke features in script: columns_front(b,FRONT,4,7.0,2.2,0.22); porch_front(b,FRONT,0.95,2.4,3.4,14); band(b,10.2,10.7,'trim',0.12)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Footprint mismatch: footprint fills U court. Separate reviewer follows.
Files: pipeline/manual/79002148.py; models/oregon/by-gers/045acfb0-5b15-4988-9705-92445c47f870/model.gltf; models/oregon/by-gers/045acfb0-5b15-4988-9705-92445c47f870/metadata.json; render1; render2; 79002148-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed: U courtyard filled by footprint; added solarium glass band + corner pavilions to held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint rectangle 2899m2 fills U courtyard and includes solarium/Georgian residence; single-volume model would misrepresent plan
