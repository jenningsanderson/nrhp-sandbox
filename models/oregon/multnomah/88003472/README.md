---
nrhp_ref: '88003472'
nrhp_refs_all:
- '88003472'
name: Kennedy, John D., Elementary School
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5736 NE Thirty-third St.
gers_id: 321a37a6-ea82-4e37-bf58-08bee8d3cf47
status: held
publishable: false
held_reason: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions;
  uniform volume misrepresents campus plan
lon: -122.6299807
lat: 45.5644786
eave_height_m: 5.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003472
quality:
  verdict: held
  held_reason: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions;
    uniform volume misrepresents campus plan
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions;
    uniform volume misrepresents campus plan
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/88003472.py
model_file: models/oregon/multnomah/models-by-gers/321a37a6-ea82-4e37-bf58-08bee8d3cf47.gltf
index: models/oregon/multnomah/index.yaml
---

# 88003472 — Kennedy, John D., Elementary School

5736 NE Thirty-third St., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan. GERS `321a37a6-ea82-4e37-bf58-08bee8d3cf47`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88003472.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88003472 — Kennedy, John D., Elementary School, Portland**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Mediterranean/Renaissance stucco school,arcaded entry 3 arches,round-headed openings,low roofs,modillioned cornice,terra-cotta friezes,photo W
Model: eave 5.2 m, total 6.8 m; GERS 321a37a6-ea82-4e37-bf58-08bee8d3cf47; Overture footprint area 4915 m2, queue height 7.7, floors 2, match score 63.0. Bespoke script pipeline/manual/88003472.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/88003472.py; models/oregon/by-gers/321a37a6-ea82-4e37-bf58-08bee8d3cf47/model.gltf; models/oregon/by-gers/321a37a6-ea82-4e37-bf58-08bee8d3cf47/metadata.json; render1; render2; 88003472-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (campus additions merged); arcaded entry (3 arches) and terra-cotta frieze band added per W photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 75x109m/5406m2 merges original 1st school with later wings/gym/additions; uniform volume misrepresents campus plan
