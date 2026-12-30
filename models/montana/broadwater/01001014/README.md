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
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01001014 Eagle Guard Station — REVIEW (Tier C tranche 3 WEST 2026-12-28)**

Match: matched GERS 5071a1b4-d695-4709-8598-61ac5a2d4baa assumptive=True tier C distanceM 204.43
Evidence: 5071a1b4 (204m,75.5m2,14.4x5.2m vs cabin 14x4.4m) accepted assumptive pair with a83a9833 tack shed (213m,25.6m2 vs 15x18ft=25.1m2): only 2 buildings in 1km envelope, size pair convergence, NRHP point offset W; No competing candidate in envelope

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001014.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001014.pdf (cache conflation/tierc-t3/cache/01001014-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 3.5} mean 3.7. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive pair identification, point offset 204m; verify in field/OSM
- Tack shed/woodshed/outhouse not modeled
- Log notch detail suggested by courses

Result: finished models/montana/broadwater/models-by-gers/5071a1b4-d695-4709-8598-61ac5a2d4baa.gltf bytes=44391 sha256=ed8f99f31878e921f86b3de719291f72426b4c5770f4b43a8b6c859a74852787
