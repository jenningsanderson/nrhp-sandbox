---
nrhp_ref: '88000087'
nrhp_refs_all:
- '88000087'
name: New Taggart Hotel
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 215 NW Greenwood Ave.
gers_id: e621d9b4-d1a2-40cb-813a-076024d725f9
status: finished
publishable: true
held_reason: null
lon: -121.31077035999999
lat: 44.05975758
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000087
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/88000087.py
model_file: models/oregon/deschutes/models-by-gers/e621d9b4-d1a2-40cb-813a-076024d725f9.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31077035999999
  lat: 44.05975758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bd06d8a2e0535ec045acb47ba807464067c8c221e5535ec0eb7a585ea80746406cadd458e7535ec023ced435a4074640de718a8ee4535ec0cbd6fa22a1074640bd06d8a2e0535ec045acb47ba8074640
  bbox:
  - -121.3109953
  - 44.059605
  - -121.3105857
  - 44.0598292
  index_anchor_offset_m: 1.84
---

# 88000087 — New Taggart Hotel

215 NW Greenwood Ave., Bend, Deschutes County, Oregon.

Status **finished**. GERS `e621d9b4-d1a2-40cb-813a-076024d725f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000087 — New Taggart Hotel, Bend**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st trapezoidal pink tuff hotel 63ft N frontage,segmental-arch sash,denticulated stone cornice,ground shop bays,flat asphalt roof,photo N facade
Model: eave 7.6 m, total 8.2 m; GERS e621d9b4-d1a2-40cb-813a-076024d725f9; Overture footprint area 423 m2, queue height None, floors None, match score 74.4. Bespoke script pipeline/manual/88000087.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/88000087.py; models/oregon/by-gers/e621d9b4-d1a2-40cb-813a-076024d725f9/model.gltf; models/oregon/by-gers/e621d9b4-d1a2-40cb-813a-076024d725f9/metadata.json; render1; render2; 88000087-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: denticulated stone cornice (12 crests) and ground shopfront glass band added per N facade photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
