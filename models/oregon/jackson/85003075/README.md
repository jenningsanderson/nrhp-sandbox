---
nrhp_ref: '85003075'
nrhp_refs_all:
- '85003075'
name: Roper, Fordyce, House--Southern Oregon Hospital
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 35 S. Second St.
gers_id: d14a9499-8261-4bde-a697-2b5c92750c8e
status: finished
publishable: true
held_reason: null
lon: -122.7121915
lat: 42.194868
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003075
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
source_script: pipeline/manual/85003075.py
model_file: models/oregon/jackson/models-by-gers/d14a9499-8261-4bde-a697-2b5c92750c8e.gltf
index: models/oregon/jackson/index.yaml
---

# 85003075 — Roper, Fordyce, House--Southern Oregon Hospital

35 S. Second St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `d14a9499-8261-4bde-a697-2b5c92750c8e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003075.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003075 — Roper, Fordyce, House--Southern Oregon Hospital, Ashland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 2st+basement Eastlake T-plan drop siding steep cedar gable diamond shingles E verandah corner-angle,2st rectangular bay gable end,segmental-arch 1/1 sash,vergeboard quatrefoil/kingpost,photo E facade bay detail
Model: eave 6.8 m, total 9.6 m, 2 modelled floor(s), gable roof; GERS d14a9499-8261-4bde-a697-2b5c92750c8e; Overture footprint area 390 m2, queue height 7.072052478790283, floors None, match score 97.5. Bespoke features in script: porch_front(b,FRONT,0.45,1.9,3.1,3); bay_front(b,FRONT,2,EAVE,0.78,2.8); chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85003075.py; models/oregon/by-gers/d14a9499-8261-4bde-a697-2b5c92750c8e/model.gltf; models/oregon/by-gers/d14a9499-8261-4bde-a697-2b5c92750c8e/metadata.json; render1; render2; 85003075-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: steepened gable (TOTAL 9.6->10.8), widened E verandah and 2st bay per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
