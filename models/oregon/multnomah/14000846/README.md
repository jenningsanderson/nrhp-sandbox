---
nrhp_ref: '14000846'
nrhp_refs_all:
- '14000846'
name: Hanthorn Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1125 SW. 12th Ave.
gers_id: b0ffdf9b-38d0-413c-aed7-a80a449dd531
status: finished
publishable: true
held_reason: null
lon: -122.68611944090908
lat: 45.51757778636364
eave_height_m: 18.5
total_height_m: 19.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000846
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
source_script: pipeline/manual/14000846.py
model_file: models/oregon/multnomah/models-by-gers/b0ffdf9b-38d0-413c-aed7-a80a449dd531.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68611944090908
  lat: 45.51757778636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000016000000909d5cf8e6ab5ec0eb27525040c24640cb14cec9e6ab5ec06e90a4ff40c2464059f78f85e8ab5ec079dc01e841c246405925a2a9e8ab5ec0df5ff36041c246409afa8a7fe9ab5ec0c7a75bd141c24640060da25ae9ab5ec0b422c55b42c24640c9a60128ebab5ec025aa5c4d43c2464070d1c952ebab5ec085fa4cac42c24640e7ea22e0ebab5ec0aed51ef642c2464081ac4c9decab5ec0fd361f3240c246403a2e9919ecab5ec050d955ed3fc24640b1d4c44cecab5ec02d793c2d3fc246400b822271eaab5ec0813518343ec24640b855b549eaab5ec03f2ce5c63ec24640eef8e582e9ab5ec02860e05e3ec246400b85beaae9ab5ec0ab2a8fc93dc24640acad3319e9ab5ec0c310397d3dc24640ad2699e6e7ab5ec0b72000dd3cc2464060ff1ab5e7ab5ec0348463963dc24640c5820c2ee7ab5ec05ea7ec4f3dc24640e9ff6673e6ab5ec0aa0ab20a40c24640909d5cf8e6ab5ec0eb27525040c24640
  bbox:
  - -122.6863168
  - 45.5174824
  - -122.6859406
  - 45.5176789
  index_anchor_offset_m: 0.85
---

# 14000846 — Hanthorn Apartments

1125 SW. 12th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b0ffdf9b-38d0-413c-aed7-a80a449dd531`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000846.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000846 — Hanthorn Apartments, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), description read and photos viewed
Evidence: Hanthorn Apartments 6st tan brick E-facing 50x100ft,darker water table/belt,russet cast-stone trim,black metal balcony rails,embedded photos rear balconies French doors,front symmetrical bays
Model: eave 18.5 m, total 19.3 m, 6 modelled floor(s), flat roof; GERS b0ffdf9b-38d0-413c-aed7-a80a449dd531; Overture footprint area 372 m2, queue height 16.72829246520996, floors 6, match score 86.2. Bespoke features in script: balconies_front(b,FRONT,6,EAVE,3); band(b,0,3.0,'accent',0.12); band(b,17.7,18.55,'trim',0.16)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were camera azimuth hiding the principal facade, flat-roof fan covering courtyards, invisible portico columns (prism chord below builder segment threshold), and dome/barrel proportions. Render2 fixes: render azimuth derived from principal-facade compass azimuth, ear-clipped flat roofs (courts left open), box columns, widened/lowered dome, raised arena barrel, Coliseum fascia/glass heights, dormer glass orientation, tower side corrections where noted in script.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/14000846.py; models/oregon/by-gers/b0ffdf9b-38d0-413c-aed7-a80a449dd531/model.gltf; models/oregon/by-gers/b0ffdf9b-38d0-413c-aed7-a80a449dd531/metadata.json; render1; render2; 14000846-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: dark water-table lowered, balcony rails kept; front belt band added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
