---
nrhp_ref: '97000581'
nrhp_refs_all:
- '97000581'
name: Minthorn Hall
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: North St. on the George Fox University Campus
gers_id: c56fc462-82dd-43bc-a692-aea32f052e51
status: finished
publishable: true
held_reason: null
lon: -122.96794605000001
lat: 45.303997933333335
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000581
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
source_script: pipeline/manual/97000581.py
model_file: models/oregon/yamhill/models-by-gers/c56fc462-82dd-43bc-a692-aea32f052e51.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.96794605000001
  lat: 45.303997933333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000097ae601bf1bd5ec0c9022670eba64640b85e2e3df5bd5ec034434f6feba64640eefec23cf5bd5ec0484a1f5fe7a64640dd26dc2bf3bd5ec0484a1f5fe7a6464097ae601bf1bd5ec0484a1f5fe7a6464097ae601bf1bd5ec0c9022670eba64640
  bbox:
  - -122.9680932
  - 45.3039359
  - -122.967841
  - 45.30406
  index_anchor_offset_m: 1.65
---

# 97000581 — Minthorn Hall

North St. on the George Fox University Campus, Newberg, Yamhill County, Oregon.

Status **finished**. GERS `c56fc462-82dd-43bc-a692-aea32f052e51`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000581 — Minthorn Hall, Newberg**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Minthorn Hall 1887/1892/1939 2st 40x60ft shingle,hip roof widow's walk originally,dormers,paired front windows,photo S elevation central pedimented portico 2 cols,shingle siding,hip roof,5-bay sides
Model: eave 7.4 m, total 9.2 m, 2 modelled floor(s), hip roof; GERS c56fc462-82dd-43bc-a692-aea32f052e51; Overture footprint area 272 m2, queue height 8.888854026794434, floors None, match score 95.0. Bespoke features in script: columns_front(b,FRONT,2,3.4,1.7,0.24); pediment_front(b,FRONT,3.9,5.0,0.26,1.7); dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000581.py; models/oregon/by-gers/c56fc462-82dd-43bc-a692-aea32f052e51/model.gltf; models/oregon/by-gers/c56fc462-82dd-43bc-a692-aea32f052e51/metadata.json; render1; render2; 97000581-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: portico enlarged to photo scale, widow's-walk rail box on hip. Regenerated bespoke script (no procedural generator), render3 saved: render3.
