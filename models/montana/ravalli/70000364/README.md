---
nrhp_ref: '70000364'
nrhp_refs_all:
- '70000364'
name: St. Mary's Church and Pharmacy
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: North Ave.
gers_id: f740a75c-83a6-4fdc-b4cf-71c63d32c80f
status: finished
publishable: true
held_reason: null
lon: -114.096224571
lat: 46.507977510000046
eave_height_m: 4.3
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000364
  review: pipeline/manual-review/70000364-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: MAJOR merged footprint 26.4x25.0m/407m2 contains old church+pharmacy+1954 church;
    model occupies west strip only. Overture h3.68 rejected (tower ~12.5m w/ cross per photo proportions).
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/70000364.py
model_file: models/montana/ravalli/models-by-gers/f740a75c-83a6-4fdc-b4cf-71c63d32c80f.gltf
index: models/montana/ravalli/index.yaml
---

# 70000364 — St. Mary's Church and Pharmacy

North Ave., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f740a75c-83a6-4fdc-b4cf-71c63d32c80f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/70000364.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

MAJOR merged footprint 26.4x25.0m/407m2 contains old church+pharmacy+1954 church; model occupies west strip only. Overture h3.68 rejected (tower ~12.5m w/ cross per photo proportions).

## Gaps

- East block of merged footprint (1954 new church, non-contributing) NOT modeled - contributing church+pharmacy only, in west strip; orientation of nave/tower within strip inferred from photo view towards southwest + pharmacy-north text
- Cupola dome approximated as pyramid; belfry X-railing simplified to rails
- Hand-carved altar/trim interior not modeled

## Judge / review summary

independentReview: recorded (separate agent)
