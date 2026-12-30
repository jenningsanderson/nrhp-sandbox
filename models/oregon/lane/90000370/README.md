---
nrhp_ref: '90000370'
nrhp_refs_all:
- '90000370'
name: University of Oregon Library and Memorial Quadrangle
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: Kincaid St. at E. Fifteenth Ave.
gers_id: 1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54
status: held
publishable: false
held_reason: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume
  misrepresents quadrangle plan
lon: -123.0777786
lat: 44.0431005
eave_height_m: 15.5
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000370
quality:
  verdict: held
  held_reason: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume
    misrepresents quadrangle plan
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single
    volume misrepresents quadrangle plan
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/90000370.py
model_file: models/oregon/lane/models-by-gers/1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54.gltf
index: models/oregon/lane/index.yaml
---

# 90000370 — University of Oregon Library and Memorial Quadrangle

Kincaid St. at E. Fifteenth Ave., Eugene, Lane County, Oregon.

Status **held** — held: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan. GERS `1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000370 — University of Oregon Library and Memorial Quadrangle, Eugene**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: Art Deco/eclectic brick library,cast-stone cresting/cornice/frieze,N facade balconies+inscription panels,Memorial Quadrangle,photo N front
Model: eave 15.5 m, total 16.4 m; GERS 1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54; Overture footprint area 9534 m2, queue height 10.74588394165039, floors 4, match score 60.7. Bespoke script pipeline/manual/90000370.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90000370.py; models/oregon/by-gers/1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54/model.gltf; models/oregon/by-gers/1a7e2d61-6810-4b6c-a4ff-a34c9ffa1d54/metadata.json; render1; render2; 90000370-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (library+quadrangle merged, 1st wings vs 3st main); inscription/cresting band and balconies strengthened per N photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 101x124m/9477m2 merges library with Memorial Quadrangle/wings; single volume misrepresents quadrangle plan
