---
nrhp_ref: 01000828
nrhp_refs_all:
- 01000828
name: Nicolai--Cake--Olson House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1903 NE Hancock St.
gers_id: 18ced1e2-cec8-42f7-b59a-65fc9e5774ba
status: finished
publishable: true
held_reason: null
lon: -122.64645401111112
lat: 45.536664555555554
eave_height_m: 6.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000828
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
source_script: pipeline/manual/01000828.py
model_file: models/oregon/multnomah/models-by-gers/18ced1e2-cec8-42f7-b59a-65fc9e5774ba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64645401111112
  lat: 45.536664555555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000002e1ede7360a95ec0b0993226b3c446406fdf597160a95ec0be11ddb3aec446404030478f5fa95ec053d1b3b4aec446404030478f5fa95ec07703bb50afc4464088580e3e5ea95ec00cc39151afc44640479792405ea95ec0f717e6a9b3c44640d593f9475fa95ec0ce9838a8b3c446400b348e475fa95ec0da18e027b3c446402e1ede7360a95ec0b0993226b3c44640
  bbox:
  - -122.646512
  - 45.5365815
  - -122.6463771
  - 45.5367329
  index_anchor_offset_m: 0.97
---

# 01000828 — Nicolai--Cake--Olson House

1903 NE Hancock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `18ced1e2-cec8-42f7-b59a-65fc9e5774ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000828.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000828 — Nicolai--Cake--Olson House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Nicolai-Cake-Olson 1905-06 Arts&Crafts 2.5st stucco over shingles 40x30ft,side gable low-pitched wide bracketed eaves,S asymmetrical 1st entrance porch W half Doric half-cols stucco piers shed roof,ribbon casements,2nd bays,W 1st bay shed roof,basement garage,photo S+W elevations
Model: eave 6.6 m, total 9.4 m, 2 modelled floor(s), gable roof; GERS 18ced1e2-cec8-42f7-b59a-65fc9e5774ba; Overture footprint area 154 m2, queue height 10.1, floors 2, match score 81.8. Bespoke features in script: porch_front(b,FRONT,0.5,2.0,3.1,3); bay_front(b,FRONT,2,EAVE,0.78,2.8); chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/01000828.py; models/oregon/by-gers/18ced1e2-cec8-42f7-b59a-65fc9e5774ba/model.gltf; models/oregon/by-gers/18ced1e2-cec8-42f7-b59a-65fc9e5774ba/metadata.json; render1; render2; 01000828-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: low-pitched side gable (TOTAL 9.4->8.7), entrance porch widened per S photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
