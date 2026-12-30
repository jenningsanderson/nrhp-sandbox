---
nrhp_ref: '96001002'
nrhp_refs_all:
- '96001002'
name: Mohawk Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 708--724 3rd Ave., SW
gers_id: 24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4
status: finished
publishable: true
held_reason: null
lon: -122.67533472857143
lat: 45.51788078571428
eave_height_m: 15.5
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001002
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
source_script: pipeline/manual/96001002.py
model_file: models/oregon/multnomah/models-by-gers/24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67533472857143
  lat: 45.51788078571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e5057d8e34ab5ec00db386414fc2464035d5eeb23aab5ec0b2d1de8552c246402804bc163eab5ec01e0fc70446c2464046c77a0f3cab5ec04219f4ef44c24640a294b5f237ab5ec0e43098bf42c246401a9d3de136ab5ec023fa10af46c24640e5057d8e34ab5ec00db386414fc24640
  bbox:
  - -122.6756646
  - 45.517662
  - -122.6750828
  - 45.5181434
  index_anchor_offset_m: 4.41
---

# 96001002 — Mohawk Building

708--724 3rd Ave., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001002.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001002 — Mohawk Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Mohawk 1903 4st masonry +c1940 addition,primary Third Ave 150ft 11 bays cast-stone fluted pilasters doubled corners,secondary Morrison 100ft 7 bays,rusticated outer/center bays,storefronts awnings,terra-cotta egg-dart belt,photo N+W elevations
Model: eave 15.5 m, total 16.4 m, 4 modelled floor(s), flat roof; GERS 24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4; Overture footprint area 1421 m2, queue height 17.9, floors 4, match score 95.0. Bespoke features in script: band(b,4.3,4.9,'trim',0.16); band(b,14.7,15.6,'trim',0.18); awning_front(b,FRONT,3.8,0.92,1.5)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96001002.py; models/oregon/by-gers/24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4/model.gltf; models/oregon/by-gers/24e0545a-5c1e-47c0-b7e5-f5f6c2770bb4/metadata.json; render1; render2; 96001002-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: awnings deepened, cornice strengthened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
