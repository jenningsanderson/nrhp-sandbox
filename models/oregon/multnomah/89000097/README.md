---
nrhp_ref: '89000097'
nrhp_refs_all:
- '89000097'
name: Deere, John, Plow Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 215 SE Morrison
gers_id: a53811e9-46ab-4312-a6c5-5b23fd878f40
status: finished
publishable: true
held_reason: null
lon: -122.6634849
lat: 45.5177287
eave_height_m: 26.0
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000097
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000097.py
model_file: models/oregon/multnomah/models-by-gers/a53811e9-46ab-4312-a6c5-5b23fd878f40.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000097 — Deere, John, Plow Company Building

215 SE Morrison, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a53811e9-46ab-4312-a6c5-5b23fd878f40`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Deere, John, Plow Company Building (89000097) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 8st red-brick industrial flat parapet, concrete bands 1-2/7-8, S main entry pilasters medallions, W loading bays, E blank, NW corbelled chimney, photos aerial+S/W
- Model: 8 modelled floors, eave 26.0 m, total 27.0 m, flat roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `a53811e9-46ab-4312-a6c5-5b23fd878f40`, footprint area 1872 m², queue height 12.555222511291504 m / floors 8, match score 79.4 (medium), NRHP point distance 1.7 m
- Bespoke features: band(b,3.4,3.9,'trim',0.12); band(b,22.5,23.0,'trim',0.12); chimneys(b,1,TOTAL+1.2); awning_front(b,FRONT,3.6,0.3,1.2)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/89000097.py`, render1, render2, `models/oregon/by-gers/a53811e9-46ab-4312-a6c5-5b23fd878f40/model.gltf`, `models/oregon/by-gers/a53811e9-46ab-4312-a6c5-5b23fd878f40/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: large corbelled NW-corner chimney added (was tiny central), entry medallion band per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
