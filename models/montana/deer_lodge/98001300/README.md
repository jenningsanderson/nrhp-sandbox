---
nrhp_ref: '98001300'
nrhp_refs_all:
- '98001300'
name: Waddell, George, House
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 506 W. Third St.
gers_id: 87b60244-0823-408e-a320-15f0bcc2c8d6
status: finished
publishable: true
held_reason: null
lon: -112.95952079999999
lat: 46.129609800000004
eave_height_m: 5.14
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001300
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Microsoft ML footprint is a 20.4x12.6 m rotated rectangle (256 m2), far
    wider than the ~9.8 m house front in photos; appears merged with a neighbouring building along W.
    Third St. House sculpted 9.8x11 m aligned to polygon south (street) edge, offset to western portion;
    offset uncertain. Polygon must not be used as house footprint.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001300.py
model_file: models/montana/deer_lodge/models-by-gers/87b60244-0823-408e-a320-15f0bcc2c8d6.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95952079999999
  lat: 46.129609800000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000006c239eec663d5cc0b20fb22c9810474022c154336b3d5cc0ac1e300f99104740e78efe976b3d5cc0b477465b951047404833164d673d5cc08ae42b81941047406c239eec663d5cc0b20fb22c98104740
  bbox:
  - -112.959692
  - 46.129532
  - -112.959407
  - 46.129671
  index_anchor_offset_m: 2.4
---

# 98001300 — Waddell, George, House

506 W. Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `87b60244-0823-408e-a320-15f0bcc2c8d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001300.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2 1/2 story, Queen Anne Style House
- steeply pitched, irregular roof; the prominent front-facing gable; patterned shingles combined with clapboard siding; and the cut-away bay
- cross gables with smaller gables as the base of the octagonal turret which rises above the entry porch
- tent-roofed turret is crowned with a ball and finial
- Each gable houses a single, rectangular window with colored glass panels
- first floor of the house is covered with clapboard siding; the second floor with imbricated shingles

## Footprint mismatch

MAJOR: Microsoft ML footprint is a 20.4x12.6 m rotated rectangle (256 m2), far wider than the ~9.8 m house front in photos; appears merged with a neighbouring building along W. Third St. House sculpted 9.8x11 m aligned to polygon south (street) edge, offset to western portion; offset uncertain. Polygon must not be used as house footprint.

## Gaps

- Exact position within merged ML polygon uncertain; house offset to western portion of street edge (West Half of Lot 11).
- Contributing garage/stable (second contributing building) not modeled; matched building is the house.
- Colors inferred from B&W photos (cream siding bands, dark shingle roof); actual paint scheme unverified.
- Rear/side window placement asymmetric per text but exact positions inferred; dormer position from photo p.1.
- Eave/ridge/turret heights from photo proportion; Overture ML height 5.14 m rejected as below 2.5-story eave.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
