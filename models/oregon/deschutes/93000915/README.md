---
nrhp_ref: '93000915'
nrhp_refs_all:
- '93000915'
name: Trinity Episcopal Church
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 469 NW. Wall St.
gers_id: 33a03860-4407-4c16-81cb-282918a8321d
status: finished
publishable: true
held_reason: null
lon: -121.31795037333333
lat: 44.055695740000004
eave_height_m: 5.6
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000915
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable** (held preserved: false). independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000915.py
model_file: models/oregon/deschutes/models-by-gers/33a03860-4407-4c16-81cb-282918a8321d.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31795037333333
  lat: 44.055695740000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000de205a2b5a545ec0d5b727a325074640d6f8f13c5d545ec031b9ac1d200746401805c1e35b545ec0c77ebb911e074640e3d7593e5c545ec0fd4ffeee1d0746407250c24c5b545ec0215a2bda1c074640dd06b5df5a545ec02c78769e1d074640c6c7821d5a545ec0866753bf1c074640de3aff7659545ec0a951a3eb1d0746402019bcf957545ec02dacc0351c0746403a950c0055545ec096c09c8f21074640b0c2d26556545ec07773a72a230746407b5688fd54545ec04c3041b22507464027ae19cf56545ec0a4e59bc827074640c729dfd858545ec0a639c31e24074640de205a2b5a545ec0d5b727a325074640
  bbox:
  - -121.3181908
  - 44.0555484
  - -121.3176874
  - 44.0559016
  index_anchor_offset_m: 4.99
---

# 93000915 — Trinity Episcopal Church

469 NW. Wall St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `33a03860-4407-4c16-81cb-282918a8321d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000915.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint is whole connected complex incl. 1951 Brooks Hall/1964 east wing; wing dates from text, massing approximate
- Ridge/cross heights estimated; Overture 6.08 rejected

## Judge / review summary

Review verdicts: Verdict: **publishable** (held preserved: false). independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000915 Trinity Episcopal Church, Bend — REVIEW**

Status: **publishable**

Evidence: Substitute (no cache nomination; NOT nomination-photo-reviewed): Oregon Heritage record read, Wikimedia 2012 photo viewed. Grey weatherboard Gothic Revival complex, steep brown roofs, front double lancet+louver+cross, red-door narthex, stone base, hall wing.

Iteration (render1 -> render2, vs substitute photo): Render1 viewed NW rear; changed to SE photo viewpoint, enlarged cross. Render2 reads nave+hall+narthex vs photo.

Gaps/held: Footprint is whole connected complex incl. later hall/parish wings (dates unverified); Overture height 6.08 rejected vs steep roof, ridge estimated. No cached nomination Text/Photos in conflation/oregon/cache for this ref and NPS not fetched per instruction; substitute sources labelled in metadata materials. 

Script: `pipeline/manual/93000915.py` · Renders: render1, render2

### Independent review (iteration 3)

Verdict: **publishable** (held preserved: false).

Evidence: Nomination Text read (1929 Late Gothic Revival, weatherboard, steep 10/12 roof, west cross-gable, 1919 parish house, later east wing/narthex, three red-brick chimneys) + Photos viewed (historic front, current front w/ narthex, cross-wing side). Sculptor had missed cache.

Fixes vs render2: Centred narthex on front gable (was offset SE) with shed+central gable, NE red door + lancet sidelights; tightened paired front lancets, widened pointed louver; cross-wing windows rectangular multi-pane (photo) not lancets; added red-brick chimneys.

Render3 viewed and checked; remaining gaps: Footprint is whole connected complex incl. 1951 Brooks Hall/1964 east wing; wing dates from text, massing approximate; Ridge/cross heights estimated; Overture 6.08 rejected.

Renders: render1, render2, render3
