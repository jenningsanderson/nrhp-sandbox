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
lon: -123.265523834375
lat: 44.564175040625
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
anchor:
  lon: -123.265523834375
  lat: 44.564175040625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000020000000f08975aafcd05ec0e3271fcc3748464085043175fcd05ec04e7cb5a338484640ad07dd6ffed05ec0a7c17e993948464024ae08a3fed05ec0cb3b3da539484640a15923ccfed05ec00cfdb8a2394846404884ebf6fed05ec0e882fa9639484640e992bb19ffd05ec01e0c86843948464095c2723affd05ec018d9846a39484640bf6f3260ffd05ec072aebc3f39484640dde40176ffd05ec030bf2e1e39484640a75b7688ffd05ec0725298f738484640fa70da9dffd05ec06cf184b938484640650d28e5ffd05ec019839895374846406067f970ffd05ec06720e05a374846406583f178ffd05ec0e46fd63b37484640fa14b655ffd05ec0aeb8382a37484640d70d25a4ffd05ec0ead621ed354846404dcb59e9ffd05ec055455d10364846404739984d00d15ec01b8f087c344846408a004cbefed05ec0fd33deb133484640a7a32df8fed05ec0f2e780c932484640a245b6f3fdd05ec04029a446324846402b9f8ac0fdd05ec0b0822914334846401318a18efdd05ec0aa4f28fa324846401faf5120fdd05ec03832eab534484640c005d9b2fcd05ec06e8d637f34484640e4f56052fcd05ec0084cf10236484640a2be1bc1fcd05ec067b04e3a3648464049a4c8b5fcd05ec0cc199b67364846405b0fbadffcd05ec055cf937c3648464055979d8ffcd05ec0962eb3be37484640f08975aafcd05ec0e3271fcc37484640
  bbox:
  - -123.2656435
  - 44.5640343
  - -123.2654005
  - 44.5642592
  index_anchor_offset_m: 3.56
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
