---
nrhp_ref: '87002318'
nrhp_refs_all:
- '87002318'
name: House at 818 South Eighth
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 818 S. Eighth
gers_id: fb360f14-c738-4668-870e-337d7c9dced5
status: finished
publishable: true
held_reason: null
lon: -111.0347567142857
lat: 45.6706155
eave_height_m: 3.43
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002318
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
  footprint_mismatch: Overture/OSM L polygon spans 11.1x19.2m in local frame with SE notch in front of
    ell; main block+ell sculpted in front ~11m per photo, rear ~8m filled with lower inferred rear wing
    to root in footprint -- rear mass unseen in photo/text and may be a merged addition, not asserted
    historic. Porch built proud in/around notch.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002318.py
model_file: models/montana/gallatin/models-by-gers/fb360f14-c738-4668-870e-337d7c9dced5.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0347567142857
  lat: 45.6706155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/gallatin-churn/phase1.json
  footprint_wkb_hex: 010300000001000000070000005495117239c25bc0023ff4eed9d5464029c8748d3bc25bc097321587d8d546407d87eccd39c25bc0e180f167d3d5464060d09dbb38c25bc09fa5d01ed4d54640665fc31d39c25bc00a568b3ed5d54640aee3ae1438c25bc0b63d8befd5d546405495117239c25bc0023ff4eed9d54640
  bbox:
  - -111.0348848
  - 45.6705141
  - -111.0346729
  - 45.6707133
  index_anchor_offset_m: 2.42
---

# 87002318 — House at 818 South Eighth

818 S. Eighth, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `fb360f14-c738-4668-870e-337d7c9dced5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002318.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, two-story, single family residence has an L-shaped plan
- open front porch that wraps around the ell across the entire front
- porch features square support posts, a ship lap sided apron, and a dentilated frieze
- two-bay facade is asymmetrical and consists of an offset front entrance
- one-over-one double hung windows and a cottage window with stained glass in the upper part
- frame construction is finished in bevel siding and diamond cut shingles in the gable ends

## Footprint mismatch

Overture/OSM L polygon spans 11.1x19.2m in local frame with SE notch in front of ell; main block+ell sculpted in front ~11m per photo, rear ~8m filled with lower inferred rear wing to root in footprint -- rear mass unseen in photo/text and may be a merged addition, not asserted historic. Porch built proud in/around notch.

## Gaps

- Rear ~8m of footprint filled with inferred lower rear wing, unseen in photo/text -- may be merged addition
- Dormers from text placed on unseen slopes, inferred
- Rear/side fenestration inferred
- Porch roof form low hip/shed per photo (significance text says gable-roofed wrap porch)
- Overture ML height 3.43m rejected; heights by photo proportion
- Garage outbuilding (non-contributing) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
