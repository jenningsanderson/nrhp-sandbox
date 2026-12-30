---
nrhp_ref: '98000229'
nrhp_refs_all:
- '98000229'
name: Flaming Arrow Ranch House and Office
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 15325 Bridger Canyon Rd.
gers_id: 54dd1bfa-8bf2-4e0c-8478-8c474f37f0c7
status: finished
publishable: true
held_reason: null
lon: -110.88404254
lat: 45.8084185
eave_height_m: 7.38
total_height_m: 9.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000229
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
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000229.py
model_file: models/montana/gallatin/models-by-gers/54dd1bfa-8bf2-4e0c-8478-8c474f37f0c7.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -110.88404254
  lat: 45.8084185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d27f208a93b85bc0a939d44a7ce74640f563384396b85bc0984ae4277ae74640e9bbb61295b85bc058c3ea3477e74640c7d79e5992b85bc0d4f2035779e74640d27f208a93b85bc0a939d44a7ce74640
  bbox:
  - -110.8841713
  - 45.8083254
  - -110.8839325
  - 45.8084806
  index_anchor_offset_m: 1.86
---

# 98000229 — Flaming Arrow Ranch House and Office

15325 Bridger Canyon Rd., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `54dd1bfa-8bf2-4e0c-8478-8c474f37f0c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000229.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- plan is of an inverted L; both wings low pitched gable roofed volumes; social wing north-south downhill, slightly dominant
- eave dormer in re-entrant corner announces main entrance; modest eave dormers midway each side of uphill wing; northwest corner three story octagonal log turret, open wood deck southwest with log balustrade
- one-story above grade uphill, social wing daylights into two-story downhill facade; stone faced foundation, all upper walls log, wood shingle roof, exposed log rafters and purlins
- downhill meadow elevation: turret left, deck right, field stone fiddle back chimney center flanked by large fixed windows, French door lower right
- south facade tall narrow divided lites to deck, kitchen door, bay window adjacent, spaced pair casements; turret all facades large fixed panes, lowest floor imbricated wood shingles
- Swedish notched corner log extensions exaggerated and V-flared; 9 to 10 inch logs, cementitious chinking; gable ends log

## Gaps

- FOOTPRINT MISMATCH: Microsoft ML rectangle 14.9x11.5m simplifies L-plan notch, octagonal turret and deck; massing restored inside ML bbox, SE quadrant is deck/notch not enclosed volume.
- Terrain slope not modeled (flat base; downhill 2-story west face vs 1-story uphill east conveyed by foundation heights).
- Chinking, half-round vs flat window casings, and imbricated turret-base shingles simplified to material bands.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
