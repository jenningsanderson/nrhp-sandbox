---
nrhp_ref: '100003033'
nrhp_refs_all:
- '100003033'
name: Santiam Pass Ski Lodge
state: oregon
county: Linn
county_slug: linn
city: Sisters
address: 64405 US 20, Willamette NF
gers_id: 6962615c-a23a-4e9a-bd52-d3f7519155a0
status: finished
publishable: true
held_reason: null
lon: -121.8652219
lat: 44.4221142
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003033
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
source_script: pipeline/manual/100003033.py
model_file: models/oregon/linn/models-by-gers/6962615c-a23a-4e9a-bd52-d3f7519155a0.gltf
index: models/oregon/linn/index.yaml
---

# 100003033 — Santiam Pass Ski Lodge

64405 US 20, Willamette NF, Sisters, Linn County, Oregon.

Status **finished**. GERS `6962615c-a23a-4e9a-bd52-d3f7519155a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003033.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100003033 — Santiam Pass Ski Lodge, Sisters**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Santiam Pass Ski Lodge 1939-40 CCC Rustic 2.5st,stone ground floor+chimneys Hogg Rock,timber upper shingle/board-batten,shake roof,embedded photos steep gable stone chimney gable end,board siding
Model: eave 6.2 m, total 8.8 m, 2 modelled floor(s), gable roof; GERS 6962615c-a23a-4e9a-bd52-d3f7519155a0; Overture footprint area 358 m2, queue height 5.036844253540039, floors None, match score 95.0. Bespoke features in script: chimneys(b,2,TOTAL,mat='stone'); band(b,0,2.8,'stone',0.14); porch_front(b,FRONT,0.5,1.8,3.0,3)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/100003033.py; models/oregon/by-gers/6962615c-a23a-4e9a-bd52-d3f7519155a0/model.gltf; models/oregon/by-gers/6962615c-a23a-4e9a-bd52-d3f7519155a0/metadata.json; render1; render2; 100003033-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stone ground floor raised, steeper shake roof, larger stone chimneys. Regenerated bespoke script (no procedural generator), render3 saved: render3.
