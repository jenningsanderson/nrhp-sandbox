---
nrhp_ref: '73001576'
nrhp_refs_all:
- '73001576'
name: Baldwin Hotel
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 31 Main St.
gers_id: 3111ae1d-ebe5-4253-83de-a12408000831
status: finished
publishable: true
held_reason: null
lon: -121.78850108000002
lat: 42.22035118
eave_height_m: 12.9
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001576
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: PUBLISHABLE. Gaps: rear unseen; eave estimated. | Verdict:
    PUBLISHABLE. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/73001576.py
model_file: models/oregon/klamath/models-by-gers/3111ae1d-ebe5-4253-83de-a12408000831.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.78850108000002
  lat: 42.22035118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000da0efc5e79725ec0313b3025371c4540ff0758ab76725ec05a0751082e1c45405443d1f272725ec06a526573301c454065ea09a675725ec042864490391c4540da0efc5e79725ec0313b3025371c4540
  bbox:
  - -121.7886579
  - 42.2201548
  - -121.7882659
  - 42.2205067
  index_anchor_offset_m: 3.94
---

# 73001576 — Baldwin Hotel

31 Main St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `3111ae1d-ebe5-4253-83de-a12408000831`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001576.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 3.12 rejected (4 stories in text/photo); eave 12.9m estimated 3.7+3x3.05
- Footprint 20.4x33.6m vs text ca.22x30.5m - close, footprint kept; rear elevation unseen, sparse windows inferred
- Independent review iteration3: facade corrected to text/photo 4-2-4 grouped bays; rear elevation unseen

## Judge / review summary

Review verdicts: Verdict: PUBLISHABLE. Gaps: rear unseen; eave estimated. | Verdict: PUBLISHABLE. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001576 Baldwin Hotel, Klamath Falls — REVIEW**

Sources: nomination Text (5pp) read, Photos (2pp) viewed; cache conflation/oregon/cache/73001576-*.pdf. Footprint 20.4x33.6m (text ca.72x100ft), GERS 3111ae1d-ebe5-4253-83de-a12408000831.
Model: 4-story brick, stone ground story w/ storefronts+lattice transom, SE facade 3-2-3 arched windows/floor, central projection+fire-escape slabs, belt courses, tin cornice, flat roof, corbeled flues.
Render1: azimuth showed rear; rear windows were single tall slits; flues too many. Fixed: az320 (SE facade+side), rear 3 floors, 3 flues/side.
Render2 vs photo: facade/storefronts/fire escape/side rhythm match; brick tone inferred (B&W photo). Overture heightM 3.12 rejected.
Verdict: PUBLISHABLE. Gaps: rear unseen; eave estimated.

### Independent review (iteration 3, 2026-12-27; reviewer did not sculpt)
Re-read cache Text, viewed Photos, render2, script and metadata.
Largest discrepancy: SE facade had 8 evenly spaced upper windows (3-2-3 in render2 review) contradicting text four bays either side of wide coupled central bay and photo 4-2-4 grouping; only 3 storefronts.
Fix: Rebuilt facade openings as grouped 4-2-4 (10/floor, segmental arch heads), 4 storefronts, narrowed fire-escape slabs so central coupled pair reads.
Render3 viewed: fix reads correctly at render scale; remaining painter-sort artifacts in the 2D preview (far-wall/roof triangles) are preview artifacts, not added geometry. Gaps/held status in metadata unchanged except as noted.
Verdict: PUBLISHABLE.
