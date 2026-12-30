---
nrhp_ref: '79002141'
nrhp_refs_all:
- '79002141'
name: Temple Beth Israel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1931 NW Flanders St.
gers_id: d347c3e1-23ca-4c9e-8f58-1444b3af0ecb
status: finished
publishable: true
held_reason: null
lon: -122.6909311
lat: 45.52599
eave_height_m: 15
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002141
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
source_script: pipeline/manual/79002141.py
model_file: models/oregon/multnomah/models-by-gers/d347c3e1-23ca-4c9e-8f58-1444b3af0ecb.gltf
index: models/oregon/multnomah/index.yaml
---

# 79002141 — Temple Beth Israel

1931 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d347c3e1-23ca-4c9e-8f58-1444b3af0ecb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002141.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002141 — Temple Beth Israel, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Temple Beth Israel 1928 Byzantine/Modernistic octagonal dome-topped elongated octagon base,100ft double dome terra-cotta tile,W 2st vaulted entry wing square towers domed turrets,stone base salmon Willamina brick,rose window,photo W entrance + aerial dome
Model: eave 15 m, total 29.5 m, 2 modelled floor(s), dome roof; GERS d347c3e1-23ca-4c9e-8f58-1444b3af0ecb; Overture footprint area 1085 m2, queue height 8.0, floors None, match score 95.0. Bespoke features in script: tower_corner(b,FRONT,1,3.6,15,2.2); tower_corner(b,FRONT,-1,3.6,15,2.2); band(b,0,3.2,'stone',0.14)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79002141.py; models/oregon/by-gers/d347c3e1-23ca-4c9e-8f58-1444b3af0ecb/model.gltf; models/oregon/by-gers/d347c3e1-23ca-4c9e-8f58-1444b3af0ecb/metadata.json; render1; render2; 79002141-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: entry towers taller with domed caps, arched entry panel added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
