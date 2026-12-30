---
nrhp_ref: '91000736'
nrhp_refs_all:
- '91000736'
name: Emhoff House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 401 Church St.
gers_id: 20046251-18d0-4cac-af32-410c897929e4
status: finished
publishable: true
held_reason: null
lon: -114.09289264285714
lat: 46.50823417142857
eave_height_m: 4.78
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000736
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint 8.3x18.0m with NE notch: N-S sequence north addition / main east gable
    / south 1-story wing fits 18m and notch used as porch ell, but polygon merges T-plan and porch detail
    into a near-rectangle; internal block splits are interpretation of S7+photos.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000736.py
model_file: models/montana/ravalli/models-by-gers/20046251-18d0-4cac-af32-410c897929e4.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09289264285714
  lat: 46.50823417142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000fb1175d5f2855cc0c89b57d00f41474036ce01ddf2855cc09b43087e0a414740cc4ef51af1855cc01ec6ff780a41474085718115f1855cc0c36e8e290e414740defe017bf1855cc0582e652a0e4147401fc07d78f1855cc0759dfccc0f414740fb1175d5f2855cc0c89b57d00f414740
  bbox:
  - -114.0929482
  - 46.5081321
  - -114.0928396
  - 46.5082951
  index_anchor_offset_m: 5.03
---

# 91000736 — Emhoff House

401 Church St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `20046251-18d0-4cac-af32-410c897929e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000736.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- This 2-story T-shaped residence with intersecting gable roofs
- one-story wing extends south from the main gable
- rubble stone foundation
- siding is clapboard
- Each gable end is decorated with spindle and scrollwork barge board
- main entrance is located on the east facade facing Church Street

## Footprint mismatch

Footprint 8.3x18.0m with NE notch: N-S sequence north addition / main east gable / south 1-story wing fits 18m and notch used as porch ell, but polygon merges T-plan and porch detail into a near-rectangle; internal block splits are interpretation of S7+photos.

## Gaps

- Photo captions (north and west / east elevations) conflict with S7 cardinal directions (entrance east, porch NE, cottage window north); model follows S7 text + footprint NE notch
- Contributing tri-gabled rear garage is a separate building not in footprint, not modeled
- Bargeboard scrollwork approximated as dentil row
- Heights by photo proportion; chimney rises above ridge
- Unseen west fenestration regularized from text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
