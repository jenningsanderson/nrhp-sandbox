---
nrhp_ref: '96000661'
nrhp_refs_all:
- '96000661'
name: Wurtz Homestead
state: montana
county: Flathead
county_slug: flathead
city: Polebridge
address: N. Fork Rd., 2 mi. N of Ford, Flathead National Forest
gers_id: b20d158f-c8fc-41eb-b346-81ab8009bea2
status: finished
publishable: true
held_reason: null
lon: -114.38853532222222
lat: 48.89895606666667
eave_height_m: 3.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000661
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
source_script: pipeline/manual/96000661.py
model_file: models/montana/flathead/models-by-gers/b20d158f-c8fc-41eb-b346-81ab8009bea2.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.38853532222222
  lat: 48.89895606666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t1/phase1.json
  footprint_wkb_hex: 01030000000100000009000000e1e58ea3de985cc0e54c6e6f1273484093b8d8fedf985cc03fe65ebb0f734840d021156bdd985cc029c46d7e0d7348408473fc06dc985cc004e21a4410734840fa754c82dc985cc0daeca3ae1073484066715a4bdc985cc098b55e1d11734840a671b90bde985cc05cf399a212734840a0b1e54bde985cc0fd32182312734840e1e58ea3de985cc0e54c6e6f12734840
  bbox:
  - -114.3886716
  - 48.8988493
  - -114.3884294
  - 48.8990062
  index_anchor_offset_m: 66.24
---

# 96000661 — Wurtz Homestead

N. Fork Rd., 2 mi. N of Ford, Flathead National Forest, Polebridge, Flathead County, Montana.

Status **finished**. GERS `b20d158f-c8fc-41eb-b346-81ab8009bea2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000661.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Square ML footprint vs rectangular house+porches; fit 2.5
- 1917 cabin, root cellar, garage, sauna not modeled
- Colours from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000661 Wurtz Homestead — REVIEW (Tier C tranche1 Flathead+Glacier 2026-12-28)**

Match: matched GERS b20d158f-c8fc-41eb-b346-81ab8009bea2 assumptive=True tier C distanceM 56.82
Evidence: b20d158f (56.8m, 171.8m2) named Wurtz Cabin accepted assumptive: only named homestead building, ML+OSM square merged footprint incl porches (footprint-fit 2.5 borderline, identity by name); db19f558 (51.8m, 57.9m2, unnamed NE) rejected: garage/outbuilding scale, no name

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000661.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000661.pdf (cache conflation/tierc-t1/cache/96000661-*.pdf, text read, photos viewed)

### Iterations
- render1 initial sculpt from text/photos, rooted in chosen footprint
- render2 JUDGE same-agent: largest discrepancy fixed (see script JUDGE r1 comments: doors/porch/dormer/sunroom/azimuth)
- render3 JUDGE same-agent: re-render vs photo viewpoint, scores below

### Critical judge (same-agent second/third pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3, 'openingsBays': 3, 'features': 3, 'materials': 3.5, 'footprintFit': 2.5} mean 3.0. Footprint-fit >=2.5 required to publish.

### Gaps
- Square ML footprint vs rectangular house+porches; fit 2.5
- 1917 cabin, root cellar, garage, sauna not modeled
- Colours from B/W photos

Result: finished models/montana/flathead/models-by-gers/b20d158f-c8fc-41eb-b346-81ab8009bea2.gltf bytes=46002 sha256=148eba4a658853d8f033128b30464878c4daca6ca55bf75c0995157e80af5b81
