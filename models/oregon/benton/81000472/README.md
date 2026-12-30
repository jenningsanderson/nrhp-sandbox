---
nrhp_ref: '81000472'
nrhp_refs_all:
- '81000472'
name: Farra, Dr. George R., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 660 SW Madison Ave.
gers_id: 4ee6c8d3-9646-430e-a6e3-b7ec7664d41a
status: finished
publishable: true
held_reason: null
lon: -123.2655018
lat: 44.564147
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000472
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
source_script: pipeline/manual/81000472.py
model_file: models/oregon/benton/models-by-gers/4ee6c8d3-9646-430e-a6e3-b7ec7664d41a.gltf
index: models/oregon/benton/index.yaml
---

# 81000472 — Farra, Dr. George R., House

660 SW Madison Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `4ee6c8d3-9646-430e-a6e3-b7ec7664d41a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000472.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000472 — Farra, Dr. George R., House, Corvallis**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Farra House 1903 Queen Anne 3.5st 50x60ft,multiplicity gables bays balconies porches,variegated siding weatherboard/shingle flared,steep longitudinal gable dormers shed/gable/gambrel,3 brick chimneys,N facade polygonal bays wraparound veranda round cols stone pedestals,photo N+E elevations
Model: eave 7.2 m, total 11.2 m, 3 modelled floor(s), gable roof; GERS 4ee6c8d3-9646-430e-a6e3-b7ec7664d41a; Overture footprint area 301 m2, queue height 6.550034523010254, floors 2, match score 86.0. Bespoke features in script: porch_front(b,FRONT,0.95,2.2,3.3,6); bay_front(b,FRONT,2,EAVE,0.28,2.8); bay_front(b,FRONT,2,EAVE,0.72,2.8); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,3,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/81000472.py; models/oregon/by-gers/4ee6c8d3-9646-430e-a6e3-b7ec7664d41a/model.gltf; models/oregon/by-gers/4ee6c8d3-9646-430e-a6e3-b7ec7664d41a/metadata.json; render1; render2; 81000472-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: porch/bays kept, dormers enlarged rhythm, chimneys taller per N elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3.
