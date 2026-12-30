---
nrhp_ref: '80003330'
nrhp_refs_all:
- '80003330'
name: Heryford Brothers Building
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 524 Center St.
gers_id: cf56923f-7e3a-477a-8f0b-298c8d832ad6
status: finished
publishable: true
held_reason: null
lon: -120.34564768571428
lat: 42.18976445714286
eave_height_m: 12.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003330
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
source_script: pipeline/manual/80003330.py
model_file: models/oregon/lake/models-by-gers/cf56923f-7e3a-477a-8f0b-298c8d832ad6.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.34564768571428
  lat: 42.18976445714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e6e555421c165ec00551f701481845407ad33e671c165ec024dbaff14f184540bf98d29f22165ec042f45abf4f1845406508b60023165ec0c57652ba4f1845404d98d5e022165ec0601e32e5431845408ccb02371c165ec084c6021544184540e6e555421c165ec00551f70148184540
  bbox:
  - -120.3458864
  - 42.189572
  - -120.3454721
  - 42.1899397
  index_anchor_offset_m: 6.27
---

# 80003330 — Heryford Brothers Building

524 Center St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `cf56923f-7e3a-477a-8f0b-298c8d832ad6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003330.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003330 — Heryford Brothers Building, Lakeview**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 3st+basement Commercial 1913 107x128ft,rusticated stone piers marble base,brick,large 1st glass copper sash,2nd casement,3rd segmental-arch sash,metal cornice flat roof,tripartite base/shaft/capital,awning,photo SW/W elevations
Model: eave 12.6 m, total 13.4 m, 3 modelled floor(s), flat roof; GERS cf56923f-7e3a-477a-8f0b-298c8d832ad6; Overture footprint area 1346 m2, queue height None, floors None, match score 95.0. Bespoke features in script: awning_front(b,FRONT,4.0,0.95,2.2); band(b,11.9,12.7,'trim',0.18); band(b,0,1.0,'stone',0.12)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003330.py; models/oregon/by-gers/cf56923f-7e3a-477a-8f0b-298c8d832ad6/model.gltf; models/oregon/by-gers/cf56923f-7e3a-477a-8f0b-298c8d832ad6/metadata.json; render1; render2; 80003330-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: prominent white metal cornice and wider awning per SW photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
