---
nrhp_ref: '86000370'
nrhp_refs_all:
- '86000370'
name: Slide Lake-Otatso Creek Patrol Cabin and Woodshed
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: N side of Otatso Creek
gers_id: ea5f742f-3d90-492f-aa18-9e5bb5a26a52
status: finished
publishable: true
held_reason: null
lon: -113.59983617999998
lat: 48.91017942
eave_height_m: 3.0
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000370
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: GERS footprint (4.9x5.8m rotated rectangle) is the cabin only; the contributing
    woodshed has no footprint in the join and is modeled ~10m east per Photos p.5 relative arrangement
    - placement inferred, not surveyed. Front gable taken as SW short edge; captions give no compass direction.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000370.py
model_file: models/montana/flathead/models-by-gers/ea5f742f-3d90-492f-aa18-9e5bb5a26a52.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.59983617999998
  lat: 48.91017942
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000d972d30b63665cc0be69faec8074484097c5c4e663665cc05e752ed681744840f0dc7bb864665cc0e85e718280744840328a8add63665cc048533d997f744840d972d30b63665cc0be69faec80744840
  bbox:
  - -113.5998975
  - 48.910144
  - -113.5997953
  - 48.9102123
  index_anchor_offset_m: 0.76
---

# 86000370 — Slide Lake-Otatso Creek Patrol Cabin and Woodshed

N side of Otatso Creek, West Glacier, Flathead County, Montana.

Status **finished**. GERS `ea5f742f-3d90-492f-aa18-9e5bb5a26a52`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular frame cabin with a wood-shingled gable roof, and medium-gauge clapboard walls
- The gable overdoor is on square posts and has diagonal bracing in its gable end
- Windows are on both sides of the entry, centered on the side walls, and are boarded over
- vertical corner board trim, exposed rafter ends, and bracketed eaves
- symmetrical fenestration, and bracketed eaves
- small, rectangular, gabled-roofed building with unshingled, exposed 1x10" roof boards

## Footprint mismatch

GERS footprint (4.9x5.8m rotated rectangle) is the cabin only; the contributing woodshed has no footprint in the join and is modeled ~10m east per Photos p.5 relative arrangement - placement inferred, not surveyed. Front gable taken as SW short edge; captions give no compass direction.

## Gaps

- Woodshed position/orientation inferred from photo p.5, no footprint
- Front-gable compass direction not stated in captions
- Heights by photo proportion (eave 2.8/ridge 4.7), superseding area-default 3.0/4.2
- Interior/rear fenestration beyond text not documented

## Judge / review summary

_No judge/review summary recorded in index.yaml._
