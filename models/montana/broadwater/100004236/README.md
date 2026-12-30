---
nrhp_ref: '100004236'
nrhp_refs_all:
- '100004236'
name: Valley Masonic Lodge No. 21
state: montana
county: Broadwater
county_slug: broadwater
city: Townsend
address: 131 South Spruce Street
gers_id: 52b35b29-0782-45c4-adf3-da7fa278d26c
status: finished
publishable: true
held_reason: null
lon: -111.5177546
lat: 46.31921097142857
eave_height_m: 5.4
total_height_m: 10.09
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004236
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004236.py
model_file: models/montana/broadwater/models-by-gers/52b35b29-0782-45c4-adf3-da7fa278d26c.gltf
index: models/montana/broadwater/index.yaml
anchor:
  lon: -111.5177546
  lat: 46.31921097142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000e32fd23021e15bc0bddb61b8df28474028f801a326e15bc0895e46b1dc2847405266de0525e15bc0fda19927d728474077bb5e9a22e15bc0f0355f80d82847400c61904f23e15bc0547fceeeda284740a243e04820e15bc09568249ddc284740e32fd23021e15bc0bddb61b8df284740
  bbox:
  - -111.5179832
  - 46.319066
  - -111.5175955
  - 46.3193274
  index_anchor_offset_m: 5.62
---

# 100004236 — Valley Masonic Lodge No. 21

131 South Spruce Street, Townsend, Broadwater County, Montana.

Status **finished**. GERS `52b35b29-0782-45c4-adf3-da7fa278d26c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004236.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, L-shaped Minimal Traditional-style building with a full daylight basement
- intersecting hip roofs sheathed in asphalt shingles
- clad in asbestos cement shingle siding
- rectangular vented cupola
- interior brick chimney pierces the north roof slope
- primary entry occurs in a slightly recessed alcove central to the facade

## Gaps

- Photos PDF absent: fetch returned 1965-byte PNG placeholder, cached at .cache-nrhp-photos/100004236.pdf; photos viewed are embedded in Text PDF pp.28-32 (0001-0004) plus basement plan p.27.
- Heights by photo proportion; Overture 5.4 m treated as eave-ish, manifest total 14.14 m rejected.
- Copper door color approximated by accent material; window glass/frame share accent color.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
