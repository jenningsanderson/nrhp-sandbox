---
nrhp_ref: '87001833'
nrhp_refs_all:
- '87001833'
name: Dokken--Nelson Funeral Home
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 113 S. Willson
gers_id: c8cde62c-ae1c-4cd3-879b-ff362de2d947
status: finished
publishable: true
held_reason: null
lon: -111.03918942857142
lat: 45.677770485714284
eave_height_m: 5.0
total_height_m: 6.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001833.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001833.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001833
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint L 32.7x22.9m: east facade 16.1m fits photo, but westward depth and NW
    block likely merge later additions and the noncontributing north garage into one OSM polygon; modeled
    as lower rear/garage massing, historic core is east portion.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001833.py
model_file: models/montana/gallatin/models-by-gers/c8cde62c-ae1c-4cd3-879b-ff362de2d947.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03918942857142
  lat: 45.677770485714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000f184b93885c25bc0ec3026fdbdd646408a8d1e647ec25bc0ec0214d9bdd6464007f41d577ec25bc06da1759ec2d646403510262081c25bc04f5ab8acc2d64640b8921d1b81c25bc01e2c088ac4d64640f16db02685c25bc03ca1d79fc4d64640f184b93885c25bc0ec3026fdbdd64640
  bbox:
  - -111.0393812
  - 45.6776687
  - -111.0389612
  - 45.6778755
  index_anchor_offset_m: 3.29
---

# 87001833 — Dokken--Nelson Funeral Home

113 S. Willson, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `c8cde62c-ae1c-4cd3-879b-ff362de2d947`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001833.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This one-story commercial building has a rectangular plan with a projecting entry bay with an oval-transomed front entrance
- The facade is symmetrical
- turreted coping and simulated buttresses adorn the front facade
- pairs of single light casements or three-part casements with small, leaded glass lights and leaded glass transoms above
- brick construction is of running bond pattern with a header course every seven courses
- flat built-up roof

## Footprint mismatch

Footprint L 32.7x22.9m: east facade 16.1m fits photo, but westward depth and NW block likely merge later additions and the noncontributing north garage into one OSM polygon; modeled as lower rear/garage massing, historic core is east portion.

## Gaps

- West/rear and NW garage massing inferred from footprint only; historic core dimensions not stated in nomination
- Garage overhead doors inferred (noncontributing addition, not photographed)
- Sign panel modeled without lettering
- Heights by photo proportion; no NRHP dimension given
- Unseen west/north fenestration inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
