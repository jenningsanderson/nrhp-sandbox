---
nrhp_ref: '87001525'
nrhp_refs_all:
- '87001525'
name: Oregon Bank Building
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 905 Main St.
gers_id: 30eb9ffe-0504-43cf-80cd-2123f4597b3a
status: finished
publishable: true
held_reason: null
lon: -121.7804062
lat: 42.22708575714286
eave_height_m: 25.0
total_height_m: 26.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001525.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001525.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001525
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001525.py
model_file: models/oregon/klamath/models-by-gers/30eb9ffe-0504-43cf-80cd-2123f4597b3a.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.7804062
  lat: 42.22708575714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f1304855ee715ec07bfe0f0b101d4540257db5fef1715ec04d7bef14171d4540183cf141f4715ec02bc5e97f141d45409acc1da2f6715ec0f19e03cb111d45403c4382f3f3715ec04076cd9a0e1d4540e45f15b9f1715ec07dc800f50b1d4540f1304855ee715ec07bfe0f0b101d4540
  bbox:
  - -121.7806783
  - 42.2269274
  - -121.7801717
  - 42.2272669
  index_anchor_offset_m: 1.14
---

# 87001525 — Oregon Bank Building

905 Main St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `30eb9ffe-0504-43cf-80cd-2123f4597b3a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001525.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001525 — Oregon Bank Building, Klamath Falls**

Verdict: publishable
Source: Nomination text (Section 7) read + nomination photos viewed, cache-first sequential NPS fetch
Evidence: 6st trapezoidal buff rug brick Gothic terra-cotta trim, 85ft Main, flat parapet terra-cotta courses darker X diaper, brick pilasters, 2st terra-cotta entry panels; photo Main SE
Model: eave 25.0m total 26.0m, rooted in Overture footprint/GERS 30eb9ffe-0504-43cf-80cd-2123f4597b3a (784m2), bespoke script pipeline/manual/87001525.py.
Iterations: render1 viewed vs photo/text (contact sheets); render2 fixes largest discrepancies — window scale reduced to sash proportions, dormers seated on roof slope (were floating), chimney moved to ridge, flat-roof cap slab tested then removed where rotated footprint caused overhang (fan+parapet geometry retained), turret enlarged, portico columns pulled to porch slab, Golf Club eave raised / Patton roof to hip where applicable. Separate reviewer to follow (not sculptor).
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/87001525.py; models/oregon/by-gers/30eb9ffe-0504-43cf-80cd-2123f4597b3a/model.gltf + metadata.json; renders render1, render2


### Independent review (separate agent, did not sculpt) — 2026-12-27
- Sources re-read/viewed: nomination Text PDF Section 7 + Photos PDF in cache + render2. Scanned PDFs have no text layer; Section 7 pages and photo pages were rendered and read as images.
- Largest discrepancy vs render2 fixed in bespoke script `pipeline/manual/87001525.py`: parapet deck cap + terra-cotta entry panels/X-diaper band; 2st S back section noted in review.
- Regenerated glTF; render3: render3 (viewed on render2/render3 contact sheet; some azimuths show rear elevation, front features are on the script FRONT edge).
- Verdict: **publishable**.
- Remaining gaps: unseen elevations inferred plain; no photo textures; heights/footprint rooted in Overture queue geometry as before.
