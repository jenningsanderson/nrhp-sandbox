---
nrhp_ref: '94000876'
nrhp_refs_all:
- '94000876'
name: City Water Department
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 336 First Ave. E.
gers_id: 7f756414-070e-49a8-8348-7e31ae20dcdc
status: finished
publishable: true
held_reason: null
lon: -114.31140945789474
lat: 48.19552496842105
eave_height_m: 5.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000876
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon is a merged 46x73m complex incl. adjoining City Hall/public-works
    buildings. Model is only the Water Department, 13.31x25.9m, front on the ENE-facing footprint segment
    (16.05,-4.64)-(12.62,8.21) extending WSW; rest of polygon left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000876.py
model_file: models/montana/flathead/models-by-gers/7f756414-070e-49a8-8348-7e31ae20dcdc.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31140945789474
  lat: 48.19552496842105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000013000000bb03e1afee935cc000c1c1830b194840d1611976f3935cc02b1895d40919484055ede41df1935cc02bfbae08fe184840c1c01836ef935cc05a65a6b4fe18484045019134ee935cc0b0eb72a5f91848403b7f2436e9935cc00e4a9869fb18484070d4658cea935cc011efef2202194840e76388adea935cc08234081802194840edad92d9ea935cc0fec57df5021948403a8d599beb935cc0261f16c50619484046387705ec935cc05555c3d9081948402248ef65ec935cc0f5a276bf0a194840aa115553ed935cc0da4e006a0f1948402c5d667def935cc064f08ba60e19484050a91265ef935cc082ad122c0e194840784a62a4f2935cc005c078060d194840fb422333f2935cc0addc0bcc0a1948406217a0c8ee935cc0350296010c194840bb03e1afee935cc000c1c1830b194840
  bbox:
  - -114.3117347
  - 48.1951186
  - -114.3111091
  - 48.1957829
  index_anchor_offset_m: 7.79
---

# 94000876 — City Water Department

336 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `7f756414-070e-49a8-8348-7e31ae20dcdc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000876.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story brick City Water Department building
- designed in the Georgian Revival style by Kalispell architect Fred Brinkman
- round-arched windows with fanlights and sidelights, the arched balustrade over the projecting entry, the pilasters with Corinthian capitals flanking the doorway, the bracketed cornice, and the ribbon of arched windows on the north
- concrete cornice has brackets and is surmounted by a concrete name plate
- basement below the first-floor windows is also white concrete, contrasting with the red brick
- front of the building is constructed of finish brick; the rear wing is constructed of local pink/orange brick

## Footprint mismatch

MAJOR: Overture/OSM polygon is a merged 46x73m complex incl. adjoining City Hall/public-works buildings. Model is only the Water Department, 13.31x25.9m, front on the ENE-facing footprint segment (16.05,-4.64)-(12.62,8.21) extending WSW; rest of polygon left empty.

## Gaps

- Name plate modeled blank (no lettering)
- Rear wing pink/orange brick vs front finish brick not color-split (single wall material in glTF palette)
- Front width from footprint segment; text width OCR-garbled, depth 85ft used
- South elevation fenestration largely inferred (alley photo p.11 only)
- Heights by photo proportion; Overture ML 5.30m is complex-wide mean

## Judge / review summary

_No judge/review summary recorded in index.yaml._
