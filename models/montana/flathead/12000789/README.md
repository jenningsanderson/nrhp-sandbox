---
nrhp_ref: '12000789'
nrhp_refs_all:
- '12000789'
name: Lockridge Medical Clinic
state: montana
county: Flathead
county_slug: flathead
city: Whitefish
address: 341 Central Ave.
gers_id: 42a1449a-1765-423d-9ef9-febbe2402272
status: finished
publishable: true
held_reason: null
lon: -114.33725805833332
lat: 48.41116768333333
eave_height_m: 7.59
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000789
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon 40.4x63.8m named ''Skyles Building'' merges later additions/neighbours
    vs nominated 128ft (39m) building; evidence form centred in polygon, large polygon portions empty.
    ML height 7.59m not used.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/12000789.py
model_file: models/montana/flathead/models-by-gers/42a1449a-1765-423d-9ef9-febbe2402272.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.33725805833332
  lat: 48.41116768333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000c00000076f464a398955cc0c9a76cfd99344840f81ff4c78f955cc028b0a5ec99344840450257c38f955cc0749da1139d3448405d2d1cad8f955cc0cbc5cecaac344840f4d6659d96955cc0ef3f8dd6ac344840d173b0a396955cc06e2b627da83448408e08217b98955cc0eba86a82a8344840dc018d8898955cc091966f229f3448409516e41d96955cc0ea99b91b9f3448401eb5d32096955cc0f7f186ea9c3448408e36339f98955cc09eee3cf19c34484076f464a398955cc0c9a76cfd99344840
  bbox:
  - -114.3374413
  - 48.4109474
  - -114.3368943
  - 48.4115246
  index_anchor_offset_m: 11.32
---

# 12000789 — Lockridge Medical Clinic

341 Central Ave., Whitefish, Flathead County, Montana.

Status **finished**. GERS `42a1449a-1765-423d-9ef9-febbe2402272`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000789.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 128-foot long, 5,000 square-foot, one-story clinic
- 64-foot long, floor-to-ceiling bank of 17 Philippine mahogany-framed windows
- white cementitious fascia, cast in a reverse curve design
- elevated bank of clerestory windows
- lapped dark stained board parapet that functioned originally as a rooftop planter
- variegated orange-brick masonry

## Footprint mismatch

MAJOR: Overture/OSM polygon 40.4x63.8m named 'Skyles Building' merges later additions/neighbours vs nominated 128ft (39m) building; evidence form centred in polygon, large polygon portions empty. ML height 7.59m not used.

## Gaps

- Photos PDF not digitized (placeholder); photos viewed embedded in Text PDF pp.26-33
- Interior, sphere planter (removed), exact bay depths inferred from 128ft/5,000sqft + photos
- Reverse-curve fascia profile simplified to white band
- East patio/vault addition proportions approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
