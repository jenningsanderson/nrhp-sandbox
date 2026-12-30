---
nrhp_ref: '84002957'
nrhp_refs_all:
- '84002957'
name: Grace Episcopal Church and Rectory
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1545 Franklin Ave.
gers_id: d08a56c9-5408-4055-96f9-a472e139ab1f
status: finished
publishable: true
held_reason: null
lon: -123.82626789411766
lat: 46.18685447058823
eave_height_m: 6.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002957
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Single merged footprint for church+parish hall+rectory complex; masses composed
    within envelope
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84002957.py
model_file: models/oregon/clatsop/models-by-gers/d08a56c9-5408-4055-96f9-a472e139ab1f.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82626789411766
  lat: 46.18685447058823
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000005e91a9ccdef45ec08dd0cfd4eb17474005d37a09dff45ec0a3906456ef174740e6c704a1e1f45ec0c17bfdffee174740e6b0fb8ee1f45ec00900e9f6ed174740e96ff893e7f45ec016246c2eed17474084c19030e7f45ec096438b6ce717474002902452e4f45ec048d455cbe71747407ff62345e4f45ec025743c0be7174740fe68931ee1f45ec03c404173e71747405783e629e1f45ec0ad6bb41ce817474023032fe9def45ec000c63368e8174740c311ff0bdff45ec03b06bf68ea174740f891b64ce1f45ec07c6b161eea174740b6fe4c73e1f45ec0938d075bec174740c3afa250e0f45ec0bd3ac780ec1747404c378941e0f45ec0d56828a4eb1747405e91a9ccdef45ec08dd0cfd4eb174740
  bbox:
  - -123.8266344
  - 46.1867384
  - -123.8260986
  - 46.1869915
  index_anchor_offset_m: 13.29
---

# 84002957 — Grace Episcopal Church and Rectory

1545 Franklin Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `d08a56c9-5408-4055-96f9-a472e139ab1f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002957.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Single merged footprint for church+parish hall+rectory complex; masses composed within envelope

## Gaps

- Tower placed NW per N-elevation photo (text says SW corner); cruciform transepts simplified to nave+porch; contributing=2, parish hall included as attached mass

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002957 Grace Episcopal Church and Rectory (Astoria) — manual review**

Sources: nomination Text + Photos cached sequentially in `conflation/oregon/cache/`, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/84002957.py`, footprint-rooted via `_oregon_builder.py` + `_oregon_helpers.py`. No generic generator, no photo textures.
Packet: `models/oregon/by-gers/d08a56c9-5408-4055-96f9-a472e139ab1f/` (metadata.json + model.gltf, 880 tris, 131353 bytes).
Status: **publishable**

View compared: N elevation vs north photos + SE view.

### Iteration 1 -> 2
Render1 rear azimuth, parish hall foreground; iter2 north azimuth: rectory E, church gable/tower center, parish hall W. Tower NW per photo (text SW). Transepts simplified.
Renders: render1, render2 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).

### Evidence / gaps
- Text: Gothic wood church steep gables/pointed stained glass/belfry tower corner spires/N porch; 1955 parish hall W; 1916 shingled rectory E cross gable; all white
- Photos viewed: N elevation church gable+tower, low parish hall, rectory house E, SE church view
- Gap: Tower placed NW per N-elevation photo (text says SW corner); cruciform transepts simplified to nave+porch; contributing=2, parish hall included as attached mass
- Footprint: Single merged footprint for church+parish hall+rectory complex; masses composed within envelope

### Independent review — iteration 3
Reviewer did not sculpt this model. Read cached nomination text in `conflation/oregon/cache/`, viewed photo pages (pdftoppm) and render2, fixed largest discrepancies in `pipeline/manual/84002957.py`, reran with argument `3`.
Status: **publishable**
Packet after iter3: `models/oregon/by-gers/d08a56c9-5408-4055-96f9-a472e139ab1f/` (986 tris, 147451 bytes, metadata iterations=3).
Fixes: Belfry tower moved NW->SW corner per nomination text (looking south from north, SW tower is right of north gable in photo 1; iter2 misread photo); cruciform transept arm added (text: cross plan, four gabled ends); porch steps, round-window mullions, parish-hall ridge skylight.
Remaining: Parish hall (1955, non-contributing) included as attached mass in merged footprint; rectory/church/parish masses composed within merged envelope; tower patterned shingles not differentiated.
Renders: render1, render2, render3 (painter-sort artifacts on some roof/wall triangles are render-only; glTF double-sided).
