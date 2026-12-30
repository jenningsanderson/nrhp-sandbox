---
nrhp_ref: '100010391'
nrhp_refs_all:
- '100010391'
name: Cumberland Presbyterian Church
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 1400 Santiam Road SE
gers_id: d47334a5-f15c-454a-96c0-4339153efb48
status: finished
publishable: true
held_reason: null
lon: -123.08810797999999
lat: 44.63572762666667
eave_height_m: 5.2
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010391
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
source_script: pipeline/manual/100010391.py
model_file: models/oregon/linn/models-by-gers/d47334a5-f15c-454a-96c0-4339153efb48.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.08810797999999
  lat: 44.63572762666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000006bdf92d2a2c55ec0c261b36d6251464035081802a5c55ec01bdbc6fa61514640d5d1cceea4c55ec0b6b9313d6151464094cb35bba4c55ec0b0b44247615146408e9834a1a4c55ec075b63643605146405e87c503a5c55ec081c0142f60514640ac0d04b7a4c55ec0ad79443b5d5146400ba30f4ca4c55ec0caee13515d5146401d9bd31ba4c55ec0259c71755b514640cb187a1fa2c55ec03c6876dd5b5146403ca3ad4aa2c55ec053d21e8a5d514640c52d3075a1c55ec08fbcbdb55d51464072a202cca1c55ec0fe518a0c6151464083f34eaaa2c55ec099e83ddf605146406bdf92d2a2c55ec0c261b36d62514640
  bbox:
  - -123.0881967
  - 44.6356036
  - -123.0879796
  - 44.6358163
  index_anchor_offset_m: 2.49
---

# 100010391 — Cumberland Presbyterian Church

1400 Santiam Road SE, Albany, Linn County, Oregon.

Status **finished**. GERS `d47334a5-f15c-454a-96c0-4339153efb48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010391.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100010391 — Cumberland Presbyterian Church, Albany**

Verdict: publishable
Source: SUBSTITUTE source labelled (NPS Photos/Text not digitized or embedded in Text); nomination text/description read where available
Evidence: SUBSTITUTE source (NPS Text+Photos not digitized): 1892 Queen Anne cross-gabled wood church,weatherboard/shingles,white,open square NW bell tower 37ft octagonal shingles Gothic belfry,ganged coloured-glass+wheel window N,1917 E addition in footprint
Model: eave 5.2 m, total 11.3 m; GERS d47334a5-f15c-454a-96c0-4339153efb48; Overture footprint area 288 m2, queue height None, floors None, match score 55.0. Bespoke script pipeline/manual/100010391.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/100010391.py; models/oregon/by-gers/d47334a5-f15c-454a-96c0-4339153efb48/model.gltf; models/oregon/by-gers/d47334a5-f15c-454a-96c0-4339153efb48/metadata.json; render1; render2; 100010391-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute description re-read (NPS Text/Photos not digitized, no substitute photo in cache); render2 compared with substitute description.
Largest discrepancy fix: substitute description only (NPS not digitized): square NW bell tower base, wheel window and cross-gable pediment added; tower to 37ft (TOTAL 11.3 kept). Regenerated bespoke script (no procedural generator), render3 saved: render3.
