---
nrhp_ref: '100006124'
nrhp_refs_all:
- '100006124'
name: Pallay Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 631 SE Taylor St.
gers_id: 8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b
status: finished
publishable: true
held_reason: null
lon: -122.65907484545455
lat: 45.51531291818182
eave_height_m: 11.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006124
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100006124.py
model_file: models/oregon/multnomah/models-by-gers/8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65907484545455
  lat: 45.51531291818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000004826964a2eaa5ec00fc69970f9c146400b61359630aa5ec0a4857071f9c14640d5c0a09630aa5ec0d74fff59f3c146401dfa38e430aa5ec0b9084268f3c146401dfa38e430aa5ec0f65a75c2f0c14640b5bae69f2aaa5ec0914d4dddf0c1464020fb0f9f2aaa5ec0987b9285f9c14640bfe902032daa5ec02d3b6986f9c146408a496e032daa5ec071cc0de1f3c146401286014b2eaa5ec071cc0de1f3c146404826964a2eaa5ec00fc69970f9c14640
  bbox:
  - -122.6592341
  - 45.5151599
  - -122.6588514
  - 45.5154274
  index_anchor_offset_m: 12.11
---

# 100006124 — Pallay Apartments

631 SE Taylor St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006124.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE: NPS Text/Photos PDFs not digitized (stub); Oregon SHPO nomination copy used and labelled

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006124 — Pallay Apartments, Portland**

Verdict: publishable
Source: SUBSTITUTE Oregon SHPO nomination copy (NPS Text/Photos PDFs not digitized, stub returned); labelled substitute in metadata/result
Evidence: SUBSTITUTE SHPO nomination copy (NPS PDFs not digitized):Pallay Apartments 1910 Classical Revival 3st 100x100ft beige brick,stucco ground story scored stone,central entry,punched windows masonry arches,bellybands brick dentils,cornice decorative parapet,U light court
Model: eave 11.6 m, total 12.4 m, 3 modelled floor(s), flat roof; GERS 8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b; Overture footprint area 733 m2, queue height 12.4, floors None, match score 83.0. Bespoke features in script: band(b,0,3.6,'trim',0.12); band(b,10.8,11.65,'trim',0.17); crests(b,FRONT,12.0,3)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/100006124.py; models/oregon/by-gers/8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b/model.gltf; models/oregon/by-gers/8d9a16bd-077b-4d83-bb1b-a6fb00a33d1b/metadata.json; render1; render2; 100006124-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute SHPO nomination evidence (labelled substitute; NPS Text/Photos stub); render2 compared side-by-side with photo.
Largest discrepancy fix: substitute: stucco ground story band softened to stone, cornice/crests strengthened, central entry porch. Regenerated bespoke script (no procedural generator), render3 saved: render3.
