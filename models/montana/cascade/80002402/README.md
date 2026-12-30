---
nrhp_ref: '80002402'
nrhp_refs_all:
- '80002402'
name: Collins, Timothy Edwards, Mansion
state: montana
county: Cascade
county_slug: cascade
city: Great Falls
address: 1003--1017 2nd Ave., NW
gers_id: 534cfb90-8c9a-480e-b5ac-573839a27d05
status: finished
publishable: true
held_reason: null
lon: -111.32956622222223
lat: 47.509965666666666
eave_height_m: 4.82
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002402
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 20.8x23.2m is verandah/porte-cochere-inclusive outline, much larger than
    50x40ft (15.2x12.2m) NRHP foundation; core inset to foundation size, verandah wraps S+E to footprint
    edges, porte-cochere fills south protrusion. Core position within polygon is interpretation.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002402.py
model_file: models/montana/cascade/models-by-gers/534cfb90-8c9a-480e-b5ac-573839a27d05.gltf
index: models/montana/cascade/index.yaml
anchor:
  lon: -111.32956622222223
  lat: 47.509965666666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000ed80eb8a19d55bc0e012807f4ac147403447567e19d55bc09545611745c14740a6eeca2e18d55bc066c1c41f45c14740be30992a18d55bc09679abae43c14740bf64e3c116d55bc066f50eb743c14740a72215c616d55bc0b35e0ce544c14740b404190115d55bc083da6fed44c147406c3eae0d15d55bc0810a47904ac14740ed80eb8a19d55bc0e012807f4ac14740
  bbox:
  - -111.329684
  - 47.509878
  - -111.329407
  - 47.510088
  index_anchor_offset_m: 4.51
---

# 80002402 — Collins, Timothy Edwards, Mansion

1003--1017 2nd Ave., NW, Great Falls, Cascade County, Montana.

Status **finished**. GERS `534cfb90-8c9a-480e-b5ac-573839a27d05`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002402.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached three and a half story Queen-Anne structure with a steeply pitched hip roof
- sweeping verandah which begins at the south entrance and stretches for 100' to the bay window on the east side
- string course of rough cut ashlar, which encircles the entire building
- soaring, paneled brick chimneys
- superstructure rests on a 50' x 40' foundation of stone which rises 4-5' from grade
- cream colored stucco which covers the original brick

## Footprint mismatch

Footprint 20.8x23.2m is verandah/porte-cochere-inclusive outline, much larger than 50x40ft (15.2x12.2m) NRHP foundation; core inset to foundation size, verandah wraps S+E to footprint edges, porte-cochere fills south protrusion. Core position within polygon is interpretation.

## Gaps

- Servant's quarters (separate contributing building south) not modeled; only matched main house
- Heights by story/photo proportion; Overture ML height 4.82m rejected as fragment, no NRHP dimensioned height
- Dormer gable forms simplified to steep hip caps; diamond-pane glazing as mullioned geometry, no photo texture
- North/west fenestration partly inferred from NW photo p.3; interior photos pp.11-19 not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
