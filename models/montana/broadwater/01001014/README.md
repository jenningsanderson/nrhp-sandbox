---
nrhp_ref: '01001014'
nrhp_refs_all:
- '01001014'
name: Eagle Guard Station
state: montana
county: Broadwater
county_slug: broadwater
city: Townsend
address: 11 mi. W of Townsend
gers_id: 5071a1b4-d695-4709-8598-61ac5a2d4baa
status: finished
publishable: true
held_reason: null
lon: -111.74447075999998
lat: 46.32392196
eave_height_m: 2.65
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001014
  review: pipeline/manual-review/01001014-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/01001014.py
model_file: models/montana/broadwater/models-by-gers/5071a1b4-d695-4709-8598-61ac5a2d4baa.gltf
index: models/montana/broadwater/index.yaml
anchor:
  lon: -111.74447075999998
  lat: 46.32392196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t3/phase1.json
  footprint_wkb_hex: 01030000000100000005000000ff53162aa4ef5bc0650113b875294740f94e2734a4ef5bc0a5bc56427729474087e69546a7ef5bc0e74fc01b772947408deb843ca7ef5bc0a6947c9175294740ff53162aa4ef5bc0650113b875294740
  bbox:
  - -111.7445847
  - 46.3239004
  - -111.7443948
  - 46.323952
  index_anchor_offset_m: 212.81
---

# 01001014 — Eagle Guard Station

11 mi. W of Townsend, Townsend, Broadwater County, Montana.

Status **finished**. GERS `5071a1b4-d695-4709-8598-61ac5a2d4baa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01001014.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive pair identification, point offset 204m; verify in field/OSM
- Tack shed/woodshed/outhouse not modeled
- Log notch detail suggested by courses

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/01001014-REVIEW.md`._
