---
nrhp_ref: '83001076'
nrhp_refs_all:
- '83001076'
name: Silver Bow Brewery Malt House
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: W of Butte off US 91
gers_id: a9ad5457-a903-4354-b2a1-859ba053f3ad
status: finished
publishable: true
held_reason: null
lon: -112.6446996
lat: 46.0057608
eave_height_m: 6.3
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001076
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001076.py
model_file: models/montana/silver_bow/models-by-gers/a9ad5457-a903-4354-b2a1-859ba053f3ad.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.6446996
  lat: 46.0057608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t4/phase1.json
  footprint_wkb_hex: 010300000001000000050000008542041c42295cc0272f3201bf0047402506819543295cc098a25c1abf0047404eb340bb43295cc0fa7abe66b9004740aeefc34142295cc05a83f755b90047408542041c42295cc0272f3201bf004740
  bbox:
  - -112.644759
  - 46.005656
  - -112.64466
  - 46.005832
  index_anchor_offset_m: 67.84
---

# 83001076 — Silver Bow Brewery Malt House

W of Butte off US 91, Butte, Silver Bow County, Montana.

Status **finished**. GERS `a9ad5457-a903-4354-b2a1-859ba053f3ad`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001076.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Washroom NW not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83001076 Silver Bow Brewery Malt House — REVIEW (Tier C tranche4 S/Central 2026-12-28)**

Match: matched GERS a9ad5457-a903-4354-b2a1-859ba053f3ad assumptive=True tier C distanceM 61.27
Evidence: a9ad5457 61m 8.1x19.7m size/orientation fit accepted assumptive; 31320bc1 E-W 20.7x9.6 rejected orientation/other

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001076.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001076.pdf (cache conflation/tierc-t4/cache/83001076-*.pdf, text read, photos viewed; Mausoleum/Wold text-only)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments where applied: ridge/pavilion/tower/doors/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 4, 'features': 3.5, 'materials': 4, 'footprintFit': 4} mean 3.9. Footprint-fit >=2.5 required to publish.

### Gaps
- Washroom NW not modeled

Result: finished models/montana/silver_bow/models-by-gers/a9ad5457-a903-4354-b2a1-859ba053f3ad.gltf bytes=76263 sha256=4cc859d32c56d82ec5839f5953efb28d4400573fd025e4da1ee574ec33930475
