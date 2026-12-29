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
lon: -114.0928939
lat: 46.5081887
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
