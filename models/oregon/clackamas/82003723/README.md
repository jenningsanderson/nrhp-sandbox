---
nrhp_ref: '82003723'
nrhp_refs_all:
- '82003723'
name: First Congregational Church of Oregon City
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 6th and John Adams Sts.
gers_id: 20ac0c30-af69-43a4-b466-362de9100017
status: finished
publishable: true
held_reason: null
lon: -122.6048965
lat: 45.354856
eave_height_m: 9.0
total_height_m: 20.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003723
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003723.py
model_file: models/oregon/clackamas/models-by-gers/20ac0c30-af69-43a4-b466-362de9100017.gltf
index: models/oregon/clackamas/index.yaml
---

# 82003723 — First Congregational Church of Oregon City

6th and John Adams Sts., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `20ac0c30-af69-43a4-b466-362de9100017`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003723.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003723 — First Congregational Church of Oregon City, Oregon City**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: late Gothic/20thC Gothic church,diagonal radial plan,semicircular Sunday School bow NW,tall pointed stained-glass windows,crenellated parapet,corner tower,photo N/W
Model: eave 9.0 m, total 12.5 m; GERS 20ac0c30-af69-43a4-b466-362de9100017; Overture footprint area 635 m2, queue height 11.3, floors None, match score 55.0. Bespoke script pipeline/manual/82003723.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/82003723.py; models/oregon/by-gers/20ac0c30-af69-43a4-b466-362de9100017/model.gltf; models/oregon/by-gers/20ac0c30-af69-43a4-b466-362de9100017/metadata.json; render1; render2; 82003723-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: octagonal corner tower raised to 66ft (TOTAL 12.5->20.1), tall lancet band and crenellated parapet added per N/W photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
