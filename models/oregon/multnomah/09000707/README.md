---
nrhp_ref: 09000707
nrhp_refs_all:
- 09000707
name: Memorial Coliseum
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1401 N. Wheeler Ave./ 300 N. Winning St.
gers_id: 91d98b4d-63fe-49a7-823d-8de9a83836cd
status: finished
publishable: true
held_reason: null
lon: -122.6694032
lat: 45.5321443
eave_height_m: 24.5
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000707
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000707.py
model_file: models/oregon/multnomah/models-by-gers/91d98b4d-63fe-49a7-823d-8de9a83836cd.gltf
index: models/oregon/multnomah/index.yaml
---

# 09000707 — Memorial Coliseum

1401 N. Wheeler Ave./ 300 N. Winning St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `91d98b4d-63fe-49a7-823d-8de9a83836cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000707.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**09000707 — Memorial Coliseum, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Memorial Coliseum 1960 International Style flat-roof square glass box 360ft/side 80-100ft high,glass 50ft 6 panels vertical +96 horizontal anodized aluminum,white acrylic plywood fascia 22ft above,concrete base,oval seating bowl visible,embedded photos glass curtain + fascia
Model: eave 22.0 m, total 22.5 m, 1 modelled floor(s), flat roof; GERS 91d98b4d-63fe-49a7-823d-8de9a83836cd; Overture footprint area 12803 m2, queue height 13.50260066986084, floors None, match score 81.7. Bespoke features in script: band(b,15.2,22.0,'trim',0.18); band(b,0,1.2,'stone',0.15)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/09000707.py; models/oregon/by-gers/91d98b4d-63fe-49a7-823d-8de9a83836cd/model.gltf; models/oregon/by-gers/91d98b4d-63fe-49a7-823d-8de9a83836cd/metadata.json; render1; render2; 09000707-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: glass wall raised to 50ft/15.2m with 22ft/6.7m fascia above (EAVE 22->24.5 total), concrete base band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
