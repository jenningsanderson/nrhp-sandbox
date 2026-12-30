---
nrhp_ref: '89000109'
nrhp_refs_all:
- '89000109'
name: Portland Fire Station No. 7
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1036 SE Stark
gers_id: 800749fe-49f0-4617-94d8-3b4c18c9a45e
status: finished
publishable: true
held_reason: null
lon: -122.65503845
lat: 45.519177649999996
eave_height_m: 7.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000109
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000109.py
model_file: models/oregon/multnomah/models-by-gers/800749fe-49f0-4617-94d8-3b4c18c9a45e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65503845
  lat: 45.519177649999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000008cf50d4ceea95ec0f3e3d47377c24640c295a24beea95ec010cf6d1d77c24640d9d77047eea95ec0861e317a6ec24640540c46dbe7a95ec02d1be7806ec24640062ae3dfe7a95ec099e08a7a77c246408cf50d4ceea95ec0f3e3d47377c24640
  bbox:
  - -122.6551695
  - 45.5189965
  - -122.6547764
  - 45.5192712
  index_anchor_offset_m: 7.44
---

# 89000109 — Portland Fire Station No. 7

1036 SE Stark, Portland, Multnomah County, Oregon.

Status **finished**. GERS `800749fe-49f0-4617-94d8-3b4c18c9a45e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint merges original + non-contributing addition (as text dimensions do); internal division at mid-width inferred from 50ft original width and addition setback inferred from photos showing east elevation exposed - division/setback line is the main uncertainty
- Skylights/ducts omitted; Overture height 4.8m matches addition only, original eave 7.6m from 2 stories+photo

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000109 Portland Fire Station No. 7 — REVIEW**

Status: **publishable**

Evidence: Cache Text read + Photos viewed (north/east elevations). Original 2-story red combed-brick ~50x100ft, low gable/hip-front roof, north 3-bay front (2 garage doors west, 3 windows east, 9 casements w/ red tile hoods), concrete belt/pilasters, stucco dormer w/ oval window+flagpole, chimney, south stepped parapet; east 1964 1.5-story flat garage + 1930 gabled handball court. Footprint 30.6x30.3m = text whole-complex ~100x110ft, subdivided west original/east addition.

Iteration (render1 -> render2, vs photo/substitute): Render1: wrong azimuth (front hidden), belt/cornice slab decks, hip-extension clutter. Render2: north-front azimuth, walls-only belt/cornice, hip-front roof receding behind enlarged dormer, handball volume lowered; front reads vs photo (garage bays, casement row, belt, dormer). Painter-sort artifacts on far-face panels remain in preview renderer only.

Gaps/held: Footprint merges original + non-contributing addition as text dimensions do; mid-width division inferred from 50ft original width - main uncertainty (photo shows original east elevation exposed, so addition extent/division needs rematch check); skylights/ducts omitted; Overture 4.8m = addition height only.

Script: `pipeline/manual/89000109.py` · Renders: render1, render2

### Iteration 3 — Independent review (reviewer did not sculpt)
Re-read cache Text Sec.7, viewed Photos pp.1-4 (north+east elevations, both views) and render2. Largest discrepancy: full-depth east addition flush with north front buried the original east elevation that both photos show exposed, and hip roof swallowed the stucco dormer. Fixed: addition set back to southern portion (garage door on its set-back north face), original east elevation exposed with paired casements/tile hoods/belt/doors per text, true low N-S gable ridge, dormer proud of north front with oval window/flagpole, larger tile hoods, sparser undocumented west windows. Rerun script arg 3, render3 viewed vs photos: north 3-bay front, dormer, exposed east strip and set-back addition/handball court read correctly; red roof triangle in PNG is painter-sort artifact. Division/setback line remains inferred (labelled in gaps), footprint matches text whole-complex dimensions, so publishable not held.

Metadata: iterations=3, independentReview recorded, renders include render3. Held: no. Verdict: **publishable**.
