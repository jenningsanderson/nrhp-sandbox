---
nrhp_ref: '14001160'
nrhp_refs_all:
- '14001160'
name: McDonald, Malcolm, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 22180 NW. Birch St.
gers_id: b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff
status: finished
publishable: true
held_reason: null
lon: -122.9046038
lat: 45.5274093
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001160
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
source_script: pipeline/manual/14001160.py
model_file: models/oregon/washington/models-by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff.gltf
index: models/oregon/washington/index.yaml
---

# 14001160 — McDonald, Malcolm, House

22180 NW. Birch St., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001160.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14001160 — McDonald, Malcolm, House, Hillsboro**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 1911-12 Craftsman 1.5st+full basement huge,wood shingle+brick Flemish accents,steep hip roof deep eaves curved brackets/purlins,broad entry porch,multiple brick chimneys,porte-cochere brick piers,embedded photos red shingle walls
Model: eave 5.8 m, total 9.0 m, 2 modelled floor(s), hip roof; GERS b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff; Overture footprint area 414 m2, queue height 7.4, floors None, match score 95.0. Bespoke features in script: porch_front(b,FRONT,0.5,2.4,3.2,3); chimneys(b,3,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/14001160.py; models/oregon/by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff/model.gltf; models/oregon/by-gers/b3cbebc8-3fa7-4834-a8cf-75bfc0e24dff/metadata.json; render1; render2; 14001160-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: porte-cochere-scale porch, taller brick chimneys per embedded photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
