---
nrhp_ref: '80003365'
nrhp_refs_all:
- '80003365'
name: Gilbert Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 319 SW Taylor St.
gers_id: 295f98db-0158-4fd0-a974-73f370c183ce
status: finished
publishable: true
held_reason: null
lon: -122.67648951999999
lat: 45.51715816
eave_height_m: 13.2
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003365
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
source_script: pipeline/manual/80003365.py
model_file: models/oregon/multnomah/models-by-gers/295f98db-0158-4fd0-a974-73f370c183ce.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67648951999999
  lat: 45.51715816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bd87f0d448ab5ec016342db132c2464007c83c974eab5ec091a5c5cf35c246402bb28cc34fab5ec0ed44ee8e31c246401612d5004aab5ec071d355702ec24640bd87f0d448ab5ec016342db132c24640
  bbox:
  - -122.6767434
  - 45.5170422
  - -122.6763203
  - 45.5172672
  index_anchor_offset_m: 3.32
---

# 80003365 — Gilbert Building

319 SW Taylor St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `295f98db-0158-4fd0-a974-73f370c183ce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003365.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003365 — Gilbert Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 4st Romanesque Revival light yellow brick 1893,arched recessed openings S+E uninterrupted to 4th,beveled brick archivolts,hipped attic ends metal/copper roof,storefront awnings,photo E+S elevations fire escape
Model: eave 13.2 m, total 15.4 m, 4 modelled floor(s), hip roof; GERS 295f98db-0158-4fd0-a974-73f370c183ce; Overture footprint area 455 m2, queue height 10.7, floors 4, match score 95.0. Bespoke features in script: band(b,12.7,13.3,'trim',0.14); awning_front(b,FRONT,3.4,0.9,1.6)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/80003365.py; models/oregon/by-gers/295f98db-0158-4fd0-a974-73f370c183ce/model.gltf; models/oregon/by-gers/295f98db-0158-4fd0-a974-73f370c183ce/metadata.json; render1; render2; 80003365-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: deeper storefront awning and stronger cornice band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
