---
nrhp_ref: '81000473'
nrhp_refs_all:
- '81000473'
name: First Congregational Church
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 8th and Madison Sts.
gers_id: 00c4f688-67a9-4293-8bc0-f2701452b891
status: finished
publishable: true
held_reason: null
lon: -123.26653462857142
lat: 44.56439947142857
eave_height_m: 10.0
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000473.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000473.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000473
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
source_script: pipeline/manual/81000473.py
model_file: models/oregon/benton/models-by-gers/00c4f688-67a9-4293-8bc0-f2701452b891.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26653462857142
  lat: 44.56439947142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000150000004cb159e40dd15ec0a779c7293a4846408effa7870dd15ec01dbe96a13b484640522c126e0dd15ec0648401953b4846401d6107840cd15ec086aa984a3f484640b237e7960cd15ec0ece5d2533f48464065f95f530cd15ec074dd4a654048464065c8b1f50cd15ec0d974a9b64048464088e64bb90cd15ec09dfa9bab4148464010c182450fd15ec0c617edf142484640abe16c840fd15ec073d712f241484640f892212210d15ec01a30ed40424846402773e26110d15ec008b18e3e414846401564158010d15ec07f29a84d414846409811836511d15ec0bd395cab3d484640501d064e11d15ec099bf9d9f3d484640fd7acf9211d15ec0944a1d893c484640d42cd0ee10d15ec09af3e7363c484640fdd98f1411d15ec0a0408e9c3b4846404c80ab860ed15ec04da48f543a4846407c04487e0ed15ec02453f4763a4846404cb159e40dd15ec0a779c7293a484640
  bbox:
  - -123.2666976
  - 44.564275
  - -123.2663773
  - 44.564543
  index_anchor_offset_m: 0.85
---

# 81000473 — First Congregational Church

8th and Madison Sts., Corvallis, Benton County, Oregon.

Status **finished**. GERS `00c4f688-67a9-4293-8bc0-f2701452b891`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000473.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000473 — First Congregational Church, Corvallis**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Georgian/Palladian brick church T-plan 65x80ft,perpendicular bisecting gables moderate pitch,N pedimented portico columns,2 chimneys,photo N
Model: eave 10.0 m, total 13.8 m; GERS 00c4f688-67a9-4293-8bc0-f2701452b891; Overture footprint area 496 m2, queue height 7.350337982177734, floors 3, match score 55.0. Bespoke script pipeline/manual/81000473.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/81000473.py; models/oregon/by-gers/00c4f688-67a9-4293-8bc0-f2701452b891/model.gltf; models/oregon/by-gers/00c4f688-67a9-4293-8bc0-f2701452b891/metadata.json; render1; render2; 81000473-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: N temple portico corrected to six colossal Tuscan columns (Sec7) with wider pediment per N photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
