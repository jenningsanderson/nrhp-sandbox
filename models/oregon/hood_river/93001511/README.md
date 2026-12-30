---
nrhp_ref: '93001511'
nrhp_refs_all:
- '93001511'
name: Mt. Hood Hotel Annex
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 102--108 Oak St.
gers_id: 0ea072eb-650e-479a-b52f-49f21b8caf09
status: finished
publishable: true
held_reason: null
lon: -121.51146694285714
lat: 45.709093071428576
eave_height_m: 10.6
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001511
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable, held=false preserved. Footprint 30.2x30.0m matches
    text 100x100ft; S storefronts/transoms, parapet stucco panels, deep cornice vs Photos pp.19/23 checked
    independently. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001511.py
model_file: models/oregon/hood_river/models-by-gers/0ea072eb-650e-479a-b52f-49f21b8caf09.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51146694285714
  lat: 45.709093071428576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000b32781cdb9605ec0a6d590b8c7da4640cd9b7928c0605ec0a0d0a1c2c7da46407ab42737c0605ec0b0b618f2beda4640470f327fbb605ec0f87c83e5beda4640eee30dd5b9605ec00fbf51e1beda4640716605d0b9605ec04230fd01c5da4640b32781cdb9605ec0a6d590b8c7da4640
  bbox:
  - -121.5117319
  - 45.7089502
  - -121.5113405
  - 45.7092212
  index_anchor_offset_m: 7.59
---

# 93001511 — Mt. Hood Hotel Annex

102--108 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `0ea072eb-650e-479a-b52f-49f21b8caf09`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001511.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Flat-ground model cannot show slope (2 stories S vs 3+basement N); courtyard modelled as roof mass, skylights simplified; sign omitted
- Independent review render2->3: Chimney was at cx+12.5 (x=10.9), outside east footprint edge x=9.8 and detached in render2; moved inside east parapet (x=8.2). Courtyard changed from raised mass to dark recessed 14x40ft well panel flush with roof + skylights. Remaining: Slope storey difference, sign, courtyard depth still simplified (labelled).

## Judge / review summary

Review verdicts: Verdict: Publishable, held=false preserved. Footprint 30.2x30.0m matches text 100x100ft; S storefronts/transoms, parapet stucco panels, deep cornice vs Photos pp.19/23 checked independently. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001511 Mt. Hood Hotel Annex (Hood River) — MANUAL REVIEW**

Publishable (held=false). GERS 0ea072eb-650e-479a-b52f-49f21b8caf09, footprint 906 m² ≈ text 100×100 ft square — match confirmed.
Evidence: nomination Text read (Sec.7): 1911–12 Commercial Style, red brick common bond, 3 stories + full basement (2 visible S, 3+basement N/E due slope), 5 bays, deep wooden cornice S+E, parapet recessed stucco panels, roof slopes W→E around 14×40 ft courtyard, corbelled chimney E end, upper 1/1 sash single/tripartite, corbelled beltcourse, S storefronts+transoms, E tall 2-story lobby windows. Photos viewed (pdftoppm pp.1,3,5,15,19,23): SE corner storefronts/transoms, parapet panels, cornice, E lobby windows, N bands + sign.
Iterations: render1 roof shed slab floated/offset and azimuth showed N; render2 inset roof slab behind parapet, courtyard mass, AZ=-40 showing S storefronts (5 bays) + upper sash + parapet panels vs photo p.19 — largest discrepancies fixed.
Gaps: flat ground (slope storey difference not shown); courtyard as roof mass, skylights simplified; HOOD RIVER HOTEL sign omitted; no Overture height (eave 10.6 m from text/photo proportions).

### INDEPENDENT REVIEW (render3)
Reviewer did not sculpt. Cache Text re-read; Photos viewed where digitized, labelled SHPO substitute re-read where cache .bad (photos NOT viewed there). Render2/script/REVIEW/metadata checked.
Largest fix: Chimney was at cx+12.5 (x=10.9), outside east footprint edge x=9.8 and detached in render2; moved inside east parapet (x=8.2). Courtyard changed from raised mass to dark recessed 14x40ft well panel flush with roof + skylights.
Verdict: Publishable, held=false preserved. Footprint 30.2x30.0m matches text 100x100ft; S storefronts/transoms, parapet stucco panels, deep cornice vs Photos pp.19/23 checked independently.
Remaining gaps: Slope storey difference, sign, courtyard depth still simplified (labelled).
Iterations: 3. Renders: render1, render2, render3.
