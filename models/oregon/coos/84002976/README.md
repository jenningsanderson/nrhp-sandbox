---
nrhp_ref: '84002976'
nrhp_refs_all:
- '84002976'
name: Tower-Flanagan House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 476 Newmark Ave.
gers_id: 393d9059-4e83-4cad-ae35-b8b54b486a11
status: finished
publishable: true
held_reason: null
lon: -124.27618883076924
lat: 43.393003069230765
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002976.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002976.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002976
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/84002976.py
model_file: models/oregon/coos/models-by-gers/393d9059-4e83-4cad-ae35-b8b54b486a11.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.27618883076924
  lat: 43.393003069230765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000d16e9978ac115fc0bb5e3f694db2454090680245ac115fc097cadb114eb24540adf13e33ad115fc0253d0cad4eb245401fdece19ac115fc04735913e52b24540a15a8ea1ad115fc005b6943d53b24540ca2f2878af115fc0e4afda464db245400c530031ae115fc0389ac8714cb2454048b368f0ad115fc0262fd7474cb2454060cac001ad115fc098bca6ac4bb24540ae50ffb4ac115fc0af40f4a44cb2454072384e65ac115fc0a3daf1704cb24540ccf67c28ac115fc01a3966344db24540d16e9978ac115fc0bb5e3f694db24540
  bbox:
  - -124.2763348
  - 43.3929344
  - -124.2761292
  - 43.3931653
  index_anchor_offset_m: 8.89
---

# 84002976 — Tower-Flanagan House

476 Newmark Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `393d9059-4e83-4cad-ae35-b8b54b486a11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002976.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002976 — Tower-Flanagan House (Coos Bay)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/84002976-Text.pdf, 84002976-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st Gothic Revival shiplap, complex steep gables 6 ends, shingled south gable/dormers, hip porches S/E; photo steep gable house

Model: bespoke `pipeline/manual/84002976.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 233 m2, GERS `393d9059-4e83-4cad-ae35-b8b54b486a11`).
Eave 4.6 m, total 8.4 m, roof `gable`, floors/opening rows 2,
front azimuth ~204deg. Features written in script: porch, gablets:2, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84002976.py`; packet `models/oregon/by-gers/393d9059-4e83-4cad-ae35-b8b54b486a11/model.gltf` +
`metadata.json` (111978 bytes, sha256 773316122169…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84002976-Text.pdf`), nomination photos viewed (`84002976-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: steep south Gothic gable with paired lancets and hip porches read as narrow dormer panels; dominant steep front gable with lancet pair and hip porch posts added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
