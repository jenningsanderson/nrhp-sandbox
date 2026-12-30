---
nrhp_ref: '89000082'
nrhp_refs_all:
- '89000082'
name: Lent, George P., Investment Properties
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1921--1927 SE 7th and 621--637 SE Harrison
gers_id: 2534f82e-a018-418e-9120-f1f3fda3b220
status: held
publishable: false
held_reason: HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties
  at two address ranges, single packet cannot represent listing
lon: -122.658949
lat: 45.5088147
eave_height_m: 5.8
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000082
quality:
  verdict: held
  held_reason: HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties
    at two address ranges, single packet cannot represent listing
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment
    properties at two address ranges, single packet cannot represent listing
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 85m2 is one 20x40ft house; listing covers
    multiple Lent investment properties at two address ranges, single packet cannot represent listing'
sculpt: sculpt.py
source_script: pipeline/manual/89000082.py
model_file: models/oregon/multnomah/models-by-gers/2534f82e-a018-418e-9120-f1f3fda3b220.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000082 — Lent, George P., Investment Properties

1921--1927 SE 7th and 621--637 SE Harrison, Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing. GERS `2534f82e-a018-418e-9120-f1f3fda3b220`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000082.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Lent, George P., Investment Properties (89000082) — Portland**

- Verdict: **held** — HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 627 Harrison house 20x40ft 1.5st S gable polygonal bay hip/jerkinhead rear, SW shed porch turned column, fishscale/diamond shingles, 2 brick chimneys; HELD listing is multiple investment properties, footprint 85m2 one house only, photos S
- Model: 2 modelled floors, eave 5.8 m, total 9.9 m, gable roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `2534f82e-a018-418e-9120-f1f3fda3b220`, footprint area 85 m², queue height 4.6 m / floors 3, match score 78.9 (medium), NRHP point distance 3.0 m
- Bespoke features: bay_front(b,FRONT,2,EAVE,0.65,2.6); porch_front(b,FRONT,0.35,1.8,2.9,2); chimneys(b,2,TOTAL)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/89000082.py`, render1, render2, `models/oregon/by-gers/2534f82e-a018-418e-9120-f1f3fda3b220/model.gltf`, `models/oregon/by-gers/2534f82e-a018-418e-9120-f1f3fda3b220/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: held — HELD footprint 85m2 is one 20x40ft house; listing covers multiple Lent investment properties at two address ranges, single packet cannot represent listing
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: HELD confirmed: polygonal bay + shed porch + front gable pediment enlarged per Sec7/photos; multi-property held stands. Regenerated bespoke script (no procedural generator), render3 saved: render3.
