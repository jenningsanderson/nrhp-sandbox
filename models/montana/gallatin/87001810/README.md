---
nrhp_ref: '87001810'
nrhp_refs_all:
- '87001810'
name: Bohart House
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 510 N. Church
gers_id: bffc0ee2-406b-4894-9b76-e62fcd2f9be2
status: finished
publishable: true
held_reason: null
lon: -111.02986691111111
lat: 45.68509857777778
eave_height_m: 6.7
total_height_m: 7.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001810.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001810.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001810
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 13.6x15.2m T-plan fits house incl. porch decks at east edge; main
    walls set back behind twin porches as photo shows. Garage/shed outbuildings not in footprint, not
    modeled.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001810.py
model_file: models/montana/gallatin/models-by-gers/bffc0ee2-406b-4894-9b76-e62fcd2f9be2.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.02986691111111
  lat: 45.68509857777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000009000000ee9cc13ae9c15bc0eccb88c1b2d74640bee4daabeac15bc00a4158d7b2d7464011fa3ec1eac15bc0a068c306b0d74640717bdd7de9c15bc0413278f3afd74640a0168387e9c15bc000d358b1aed74640ee152708e8c15bc0e25d899baed74640e3c62de6e7c15bc081e7830ab3d7464065fed137e9c15bc075dda51eb3d74640ee9cc13ae9c15bc0eccb88c1b2d74640
  bbox:
  - -111.0299533
  - 45.6850161
  - -111.029779
  - 45.6851538
  index_anchor_offset_m: 0.28
---

# 87001810 — Bohart House

510 N. Church, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `bffc0ee2-406b-4894-9b76-e62fcd2f9be2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001810.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached, one-story, single family, brick residence has a T-shaped plan
- two hipped roof porches extending from the combination gable-hipped roof
- porches are finished with wooden decks, chamfered support posts and small knee braces with inset spindle work
- two-bay facade is symmetrical and consists of a central front entrance with one-over-one double-hung window
- structure rests on a stone foundation
- axis of the roof is parallel to the street and two small gablets with stagger butt shingles protrude at the ends of the gable roof line

## Footprint mismatch

Minor: footprint 13.6x15.2m T-plan fits house incl. porch decks at east edge; main walls set back behind twin porches as photo shows. Garage/shed outbuildings not in footprint, not modeled.

## Gaps

- Photo dark/tree-obscured: porch window positions and gablet exact form approximate
- Overture/USGS 6.7m taken as ridge total, eave 3.5m (1 story); total 7.55m includes chimney. Prior 6.7m eave rejected
- Rear ell fenestration inferred; no rear photo. Knee-brace/spindle detail simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml._
