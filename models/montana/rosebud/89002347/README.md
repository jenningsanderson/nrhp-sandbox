---
nrhp_ref: '89002347'
nrhp_refs_all:
- '89002347'
name: Cold Springs Ranch House
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: US 12 W.
gers_id: 3ba79cb5-60d3-4407-80ba-536b6f6bae3f
status: finished
publishable: true
held_reason: null
lon: -106.71874121111111
lat: 46.27953097777778
eave_height_m: 3.25
total_height_m: 6.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002347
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
source_script: pipeline/manual/89002347.py
model_file: models/montana/rosebud/models-by-gers/3ba79cb5-60d3-4407-80ba-536b6f6bae3f.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.71874121111111
  lat: 46.27953097777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t5/phase1.json
  footprint_wkb_hex: 010300000001000000090000007bb6b35403ae5ac0a2f6b6f4c323474072ef2b20fead5ac090b9d7eec3234740b4b0a71dfead5ac0bd7383fcc72347403795fbd3fcad5ac094f4d5fac723474043b6e2d1fcad5ac0cd2e2988cb234740ee0ad869ffad5ac08c6dad8acb234740188a856bffad5ac099695611c9234740f217c45103ae5ac016e75e16c92347407bb6b35403ae5ac0a2f6b6f4c3234740
  bbox:
  - -106.7189533
  - 46.2794169
  - -106.7185559
  - 46.2796491
  index_anchor_offset_m: 1.72
---

# 89002347 — Cold Springs Ranch House

US 12 W., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `3ba79cb5-60d3-4407-80ba-536b6f6bae3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89002347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Merged oversize polygon 550m2; main rectangle deeper than text floorplate
- Garage wing oversize for 2-car, roof simplified
- Colours from B/W photos + log text

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89002347 Cold Springs Ranch House — REVIEW (Tier C tranche5 east/north 2026-12-28)**

Match: matched GERS 3ba79cb5-60d3-4407-80ba-536b6f6bae3f assumptive=True tier C distanceM 61.6
Evidence: Nearest 3ba79cb5 (62m E, L-polygon 550m2: main SW rectangle 24.4x17.3m + NE wing 12.2x12m) accepted assumptive as house+NE garage merged; 234 US Highway 12 address in north outbuilding of same cluster, outbuildings N/W per text; 70f3bb27 (84m W, 358m2 square) and d9510fc9 (138m W long) rejected west outbuildings/equipment shed; 7696f682 north 116m2 rejected outbuilding despite containing address point; Footprint oversize vs ~3000sqft main+garage; house modeled on main rectangle, garage on NE wing, footprint-fit 2.5/5 borderline pass

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002347.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002347.pdf (cache conflation/tierc-t5/cache/89002347-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: tower/dormer/garage/gable/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 4, 'materials': 4, 'footprintFit': 2.5} mean 3.5. Footprint-fit >=2.5 required to publish.

### Gaps
- Merged oversize polygon 550m2; main rectangle deeper than text floorplate
- Garage wing oversize for 2-car, roof simplified
- Colours from B/W photos + log text

Result: finished models/montana/rosebud/models-by-gers/3ba79cb5-60d3-4407-80ba-536b6f6bae3f.gltf bytes=100421 sha256=8d0efc8632e47a18c8db1a1a12625c65c1a560efa7a112add2ea8759fd6d6785
