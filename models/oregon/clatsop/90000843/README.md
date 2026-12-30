---
nrhp_ref: '90000843'
nrhp_refs_all:
- '90000843'
name: Astoria Elks Building
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 453 Eleventh St.
gers_id: c79d1a05-319d-43e5-8984-d8af3637b4a6
status: finished
publishable: true
held_reason: null
lon: -123.83211227142858
lat: 46.18791137142858
eave_height_m: 13.5
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000843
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
source_script: pipeline/manual/90000843.py
model_file: models/oregon/clatsop/models-by-gers/c79d1a05-319d-43e5-8984-d8af3637b4a6.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83211227142858
  lat: 46.18791137142858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045a79d503ef55ec073e4373b0818474022ffcc203ef55ec009e1d1c6111847405ce0979f40f55ec0e59425df1118474066097c8f44f55ec0fd0406ff111847402a64f89944f55ec063601dc70f1847405411b8bf44f55ec079454b790818474045a79d503ef55ec073e4373b08184740
  bbox:
  - -123.8323211
  - 46.1877512
  - -123.831917
  - 46.1880492
  index_anchor_offset_m: 4.6
---

# 90000843 — Astoria Elks Building

453 Eleventh St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `c79d1a05-319d-43e5-8984-d8af3637b4a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000843 — Astoria Elks Building, Astoria**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Astoria Elks 1923 Renaissance Revival square 3st concrete variegated brick veneer pilasters terra-cotta/crimped iron,E elevation 6 bays plate glass storefronts,entry terra-cotta BPOE emblem arch,upper paired windows diamond spandrels cornice parapet crest,photo E+corner elevations
Model: eave 13.5 m, total 14.4 m, 3 modelled floor(s), flat roof; GERS c79d1a05-319d-43e5-8984-d8af3637b4a6; Overture footprint area 981 m2, queue height None, floors 4, match score 81.7. Bespoke features in script: band(b,4.6,5.15,'trim',0.16); band(b,12.7,13.55,'trim',0.2); crests(b,FRONT,14.0,3)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90000843.py; models/oregon/by-gers/c79d1a05-319d-43e5-8984-d8af3637b4a6/model.gltf; models/oregon/by-gers/c79d1a05-319d-43e5-8984-d8af3637b4a6/metadata.json; render1; render2; 90000843-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: terra-cotta band/cornice and entry crest strengthened per E elevation Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
