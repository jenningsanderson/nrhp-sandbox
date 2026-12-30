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
lon: -122.6048832142857
lat: 45.354872431428575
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
anchor:
  lon: -122.6048832142857
  lat: 45.354872431428575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000023000000f03499f1b6a65ec08ac67f2667ad464050cd40c0b5a65ec072e0d57267ad46400e999768b5a65ec0664cc11a67ad46403fada23fb4a65ec07769c36169ad464014426216b5a65ec0e1bd59396aad46404ae5924fb4a65ec03abb6bbf6bad4640c81d801eb4a65ec08253c48e6bad4640c2d375f2b3a65ec064682be56bad464009e29755b3a65ec017b776476bad46405d6dc5feb2a65ec01ca2c0f16bad4640695dfe9eb3a65ec0bd51d0926cad4640397d3d5fb3a65ec05dd3cd0f6dad46403375b22fb4a65ec04baa5be26dad4640333097f9b3a65ec021b5e44c6ead4640afc10cd7b4a65ec0c7c5072c6fad464020634914b5a65ec00f023cb36ead46405cc0159ab5a65ec0a97e4a3a6fad46408556ccadb5a65ec0f7d3da8f6fad46402cc6af0eb6a65ec0d23f773870ad464091a22996b6a65ec0ea0b7ca070ad4640f695ac2fb7a65ec03100f9b770ad4640de0b27c4b7a65ec0c05ebc7a70ad4640cb6f873cb8a65ec09122d7f26fad4640f54a5986b8a65ec0038294336fad4640a2630795b8a65ec080eb2f606ead4640190a33c8b8a65ec0f7915b936ead464078859911b9a65ec0631a3c026ead464042fc0d24b9a65ec02d91b0146ead4640ee258dd1baa65ec0e175a2c96aad464048e757ceb9a65ec011b8bfc469ad4640f475cf70b9a65ec0cfdc9e7b6aad46406c36a0efb8a65ec0b2dd98f969ad4640e95784acb8a65ec0f95b4c7d6aad4640cc16ff2db7a65ec0b29b19fd68ad4640f03499f1b6a65ec08ac67f2667ad4640
  bbox:
  - -122.6051525
  - 45.354709
  - -122.604675
  - 45.3550024
  index_anchor_offset_m: 2.09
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
