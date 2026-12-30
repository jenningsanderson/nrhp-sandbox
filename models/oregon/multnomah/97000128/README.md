---
nrhp_ref: '97000128'
nrhp_refs_all:
- '97000128'
name: Olympic Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 707 N.W. 19th St.
gers_id: cf7ba33c-19fd-4df8-9d6c-1acae56eaf44
status: finished
publishable: true
held_reason: null
lon: -122.69068355555555
lat: 45.52802495555555
eave_height_m: 10.8
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000128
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
source_script: pipeline/manual/97000128.py
model_file: models/oregon/multnomah/models-by-gers/cf7ba33c-19fd-4df8-9d6c-1acae56eaf44.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69068355555555
  lat: 45.52802495555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000028b9c32632ac5ec0c3a27d079ac3464019b1aab937ac5ec040f273e899c34640075dc2a137ac5ec0b5cb6db191c3464063473e0a32ac5ec0cd3b4ed191c346405d424f1432ac5ec007488f3a95c34640a3cb9bc335ac5ec07e92962595c34640c12962c735ac5ec01e28017b96c346402ebeb21c32ac5ec0a7ddf98f96c3464028b9c32632ac5ec0c3a27d079ac34640
  bbox:
  - -122.6909012
  - 45.5278837
  - -122.6905542
  - 45.5281381
  index_anchor_offset_m: 12.32
---

# 97000128 — Olympic Apartment Building

707 N.W. 19th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cf7ba33c-19fd-4df8-9d6c-1acae56eaf44`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000128 — Olympic Apartment Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Olympic Apartments Spanish Colonial Revival 3st U-shaped RC,primary 19th Ave symmetrical legs 42ft courtyard entry,heavy Spanish applique mission parapet crests tile insets,photo E+S facades fire escapes
Model: eave 10.8 m, total 11.7 m, 3 modelled floor(s), flat roof; GERS cf7ba33c-19fd-4df8-9d6c-1acae56eaf44; Overture footprint area 662 m2, queue height 11.7, floors 3, match score 86.0. Bespoke features in script: crests(b,FRONT,11.2,4); band(b,10.1,10.85,'trim',0.15)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000128.py; models/oregon/by-gers/cf7ba33c-19fd-4df8-9d6c-1acae56eaf44/model.gltf; models/oregon/by-gers/cf7ba33c-19fd-4df8-9d6c-1acae56eaf44/metadata.json; render1; render2; 97000128-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: mission parapet crests raised/enlarged per E facade. Regenerated bespoke script (no procedural generator), render3 saved: render3.
