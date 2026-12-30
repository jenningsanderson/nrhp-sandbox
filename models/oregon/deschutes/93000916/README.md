---
nrhp_ref: '93000916'
nrhp_refs_all:
- '93000916'
name: Bend High School
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 529 NW. Wall St.
gers_id: 58f4b80d-a6ec-4ab9-a82a-93269d0c5e87
status: held
publishable: false
held_reason: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform
  block misstates U massing
lon: -121.3161485
lat: 44.0562551
eave_height_m: 10.5
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000916
quality:
  verdict: held
  held_reason: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform
    block misstates U massing
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan;
    uniform block misstates U massing
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/93000916.py
model_file: models/oregon/deschutes/models-by-gers/58f4b80d-a6ec-4ab9-a82a-93269d0c5e87.gltf
index: models/oregon/deschutes/index.yaml
---

# 93000916 — Bend High School

529 NW. Wall St., Bend, Deschutes County, Oregon.

Status **held** — held: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing. GERS `58f4b80d-a6ec-4ab9-a82a-93269d0c5e87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000916.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000916 — Bend High School, Bend**

Verdict: held
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st+high basement Beaux Arts brick/limestone school,U footprint 120x247ft,central tripartite arched portico,stone string courses/cornice balustrade parapet,photo front/side
Model: eave 10.5 m, total 11.4 m; GERS 58f4b80d-a6ec-4ab9-a82a-93269d0c5e87; Overture footprint area 2254 m2, queue height 5.616556167602539, floors 3, match score 55.0. Bespoke script pipeline/manual/93000916.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/93000916.py; models/oregon/by-gers/58f4b80d-a6ec-4ab9-a82a-93269d0c5e87/model.gltf; models/oregon/by-gers/58f4b80d-a6ec-4ab9-a82a-93269d0c5e87/metadata.json; render1; render2; 93000916-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (footprint fragment vs 120x247ft U/E plan); tripartite arched portico and balustrade parapet strengthened per front photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason: HELD footprint 84x77m diagonal fragment/addition does not match 120x247ft U plan; uniform block misstates U massing
