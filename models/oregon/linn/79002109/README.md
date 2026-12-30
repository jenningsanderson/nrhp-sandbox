---
nrhp_ref: '79002109'
nrhp_refs_all:
- '79002109'
name: Flinn Block
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 222 SW 1st Ave.
gers_id: 94a5249f-451d-4a17-9186-8ccd9e4196c3
status: finished
publishable: true
held_reason: null
lon: -123.10687822
lat: 44.637006480000004
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002109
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
source_script: pipeline/manual/79002109.py
model_file: models/oregon/linn/models-by-gers/94a5249f-451d-4a17-9186-8ccd9e4196c3.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.10687822
  lat: 44.637006480000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a0000000830760cd9c65ec0713150638c514640d2753cc1d9c65ec089450c3b8c51464079196ab9d8c65ec0282e22e582514640fe9364c2d4c65ec0223da0c7835146407b5688fdd4c65ec039317fe08551464016a8209ad4c65ec056a64ef68551464028e26366d5c65ec0358930348d51464039190bf9d6c65ec0ff756eda8c514640b56565a0d7c65ec0d6c8aeb48c5146400830760cd9c65ec0713150638c514640
  bbox:
  - -123.1070407
  - 44.6368071
  - -123.1067262
  - 44.6371217
  index_anchor_offset_m: 1.19
---

# 79002109 — Flinn Block

222 SW 1st Ave., Albany, Linn County, Oregon.

Status **finished**. GERS `94a5249f-451d-4a17-9186-8ccd9e4196c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002109 — Flinn Block, Albany**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: 2st 68x100ft brick stucco cast-iron facade flat roof (mansard removed c1911),storefront bays cast-iron pilasters round-arch entry,2nd wide central+2 narrow end bays paired 1/1,ornate cornice dentils paneled parapet name,photo front E street elevation
Model: eave 8.6 m, total 9.4 m, 2 modelled floor(s), flat roof; GERS 94a5249f-451d-4a17-9186-8ccd9e4196c3; Overture footprint area 670 m2, queue height None, floors None, match score 95.0. Bespoke features in script: band(b,4.1,4.55,'trim',0.16); band(b,8.2,8.9,'trim',0.2); crests(b,FRONT,8.9,3)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79002109.py; models/oregon/by-gers/94a5249f-451d-4a17-9186-8ccd9e4196c3/model.gltf; models/oregon/by-gers/94a5249f-451d-4a17-9186-8ccd9e4196c3/metadata.json; render1; render2; 79002109-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stronger parapet/name panel and belt cornice per front-elevation photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
