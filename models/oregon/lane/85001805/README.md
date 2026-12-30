---
nrhp_ref: '85001805'
nrhp_refs_all:
- '85001805'
name: US Post Office
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 520 Willamette St.
gers_id: 88d09929-3d19-4612-9d88-1cf90db045fb
status: finished
publishable: true
held_reason: null
lon: -123.09334741428572
lat: 44.05401526428572
eave_height_m: 9.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001805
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
source_script: pipeline/manual/85001805.py
model_file: models/oregon/lane/models-by-gers/88d09929-3d19-4612-9d88-1cf90db045fb.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09334741428572
  lat: 44.05401526428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000e0000005b6e7a61fcc55ec07b1d273bec064640ccca9b68fcc55ec0de9f9cb2e40646401bb96e4af9c55ec0cc62bdace40646407ad8b04bf9c55ec0d39bf639e3064640c5f87a08f4c55ec0d9a0e52fe30646407d1b0703f4c55ec0300219f0e8064640009efefdf3c55ec062e98da4ee0646409836774ff9c55ec05ce49eaeee0646405775fb51f9c55ec069e04735ec064640bb20c77bfac55ec0281fcc37ec06464080338c16fbc55ec0bddea238ec06464062760591fbc55ec0529e7939ec064640fcf21318fcc55ec0e65d503aec0646405b6e7a61fcc55ec07b1d273bec064640
  bbox:
  - -123.0935308
  - 44.0538082
  - -123.0930171
  - 44.054159
  index_anchor_offset_m: 12.13
---

# 85001805 — US Post Office

520 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `88d09929-3d19-4612-9d88-1cf90db045fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001805.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001805 — US Post Office, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Eugene Post Office 2st flat roof RC,terra-cotta central section 7 bays fluted pilasters,molded spandrels,buff brick wings,granite entry stairs buttresses bronze torches,E front,photo front facade
Model: eave 9.6 m, total 10.3 m, 2 modelled floor(s), flat roof; GERS 88d09929-3d19-4612-9d88-1cf90db045fb; Overture footprint area 1391 m2, queue height None, floors None, match score 91.7. Bespoke features in script: columns_front(b,FRONT,8,9.2,0.55,0.62); band(b,8.9,9.65,'trim',0.16); b.box('trim',b.cx-8,b.cy+6,10.3,12.2,4,4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85001805.py; models/oregon/by-gers/88d09929-3d19-4612-9d88-1cf90db045fb/model.gltf; models/oregon/by-gers/88d09929-3d19-4612-9d88-1cf90db045fb/metadata.json; render1; render2; 85001805-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: pilaster portico widened toward 7-bay terra-cotta center, entry steps band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
