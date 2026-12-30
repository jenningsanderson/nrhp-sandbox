---
nrhp_ref: '70000362'
nrhp_refs_all:
- '70000362'
name: Canyon Creek Laboratory of the U.S. Public Health Service
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: W of Hamilton city limits
gers_id: f4973c5b-cb7e-4753-aeac-a1a27dc37354
status: finished
publishable: true
held_reason: null
lon: -114.18111764
lat: 46.25359978
eave_height_m: 3.9
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000362
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/70000362.py
model_file: models/montana/ravalli/models-by-gers/f4973c5b-cb7e-4753-aeac-a1a27dc37354.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.18111764
  lat: 46.25359978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 010300000001000000050000004dc00a4b978b5cc025f0e2587220474096eb6d33958b5cc03cd054997320474024b48aa3978b5cc0dfaef25f7b204740db8827bb998b5cc0330faa1e7a2047404dc00a4b978b5cc025f0e25872204740
  bbox:
  - -114.181258
  - 46.2534896
  - -114.1809815
  - 46.2537651
  index_anchor_offset_m: 53.88
---

# 70000362 — Canyon Creek Laboratory of the U.S. Public Health Service

W of Hamilton city limits, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `f4973c5b-cb7e-4753-aeac-a1a27dc37354`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/70000362.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Assumptive: thin nomination, no lab name/address point on footprint; verify 82 Ricketts identity in field/OSM
- Interior museum exhibits not modeled
- Colours brick/stone from text, B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**70000362 Canyon Creek Laboratory of the U.S. Public Health Service — REVIEW (Tier C tranche 3 WEST 2026-12-28)**

Match: matched GERS f4973c5b-cb7e-4753-aeac-a1a27dc37354 assumptive=True tier C distanceM 35.89
Evidence: Recheck of prior thin/ambiguous screen: f4973c5b (36m,309m2,28.6x10.6m=2.7:1, 82 Ricketts Road at edge) accepted assumptive: proportions match photo long brick school/lab, nearest candidate, Ricketts Road convergence; 8a21c867 Hamilton Players (45m,513m2,28x19m, contains Hamilton Playhouse + 100 Ricketts Road) rejected: theatre-scale playhouse, proportions 1.5:1 vs photo 2.7:1; 071ac864/653484c3/0da4631f Ricketts houses rejected addressed 110/81/101, farther, house plans

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000362.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000362.pdf (cache conflation/tierc-t3/cache/70000362-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3, 'materials': 3.5, 'footprintFit': 3.5} mean 3.4. Footprint-fit >=2.5 required to publish.

### Gaps
- Assumptive: thin nomination, no lab name/address point on footprint; verify 82 Ricketts identity in field/OSM
- Interior museum exhibits not modeled
- Colours brick/stone from text, B/W photos

Result: finished models/montana/ravalli/models-by-gers/f4973c5b-cb7e-4753-aeac-a1a27dc37354.gltf bytes=44378 sha256=84adfd6cf9939ce6520f137818bc16902552437b4e6c690d2830913c6c346a5f
