---
nrhp_ref: '93001570'
nrhp_refs_all:
- '93001570'
name: Packard Service Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 121 NW. Twenty-Third Ave.
gers_id: 2ecdbf93-a7e0-4d81-99df-2b3184e2f53d
status: finished
publishable: true
held_reason: null
lon: -122.69870452857143
lat: 45.524232028571426
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001570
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
source_script: pipeline/manual/93001570.py
model_file: models/oregon/multnomah/models-by-gers/2ecdbf93-a7e0-4d81-99df-2b3184e2f53d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69870452857143
  lat: 45.524232028571426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e5338fb2b4ac5ec0809076ed1cc346402e3a596abdac5ec09ea921bb1cc34640f46f97fdbaac5ec0239ae55718c346405969520abaac5ec0e9b57e9f16c34640e5057d8eb4ac5ec0cb9cd3d116c34640e51c86a0b4ac5ec0a516a5df19c34640e5338fb2b4ac5ec0809076ed1cc34640
  bbox:
  - -122.699061
  - 45.5241279
  - -122.6985203
  - 45.5243203
  index_anchor_offset_m: 3.76
---

# 93001570 — Packard Service Building

121 NW. Twenty-Third Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2ecdbf93-a7e0-4d81-99df-2b3184e2f53d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001570.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001570 — Packard Service Building, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Packard Service 2st 23rd Ave/1st Westover trapezoidal,RC brick Flemish bond English-bond reds,herringbone spandrels diamond tile panels,parapet cement cap cast-stone balls,raised center parapet,3 divisions wide windows,photo E facade
Model: eave 7.4 m, total 8.1 m, 2 modelled floor(s), flat roof; GERS 2ecdbf93-a7e0-4d81-99df-2b3184e2f53d; Overture footprint area 706 m2, queue height 7.4, floors None, match score 95.0. Bespoke features in script: crests(b,FRONT,7.7,7); band(b,6.9,7.45,'trim',0.16)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/93001570.py; models/oregon/by-gers/2ecdbf93-a7e0-4d81-99df-2b3184e2f53d/model.gltf; models/oregon/by-gers/2ecdbf93-a7e0-4d81-99df-2b3184e2f53d/metadata.json; render1; render2; 93001570-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: raised center parapet crest row reduced to cast-stone balls scale, stronger cap band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
