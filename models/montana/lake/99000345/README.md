---
nrhp_ref: '99000345'
nrhp_refs_all:
- '99000345'
name: St. Joseph's Catholic Church
state: montana
county: Lake
county_slug: lake
city: Moiese
address: D'Aste Townsite
gers_id: 68b4f542-be35-4651-bea3-11043b1cb300
status: finished
publishable: true
held_reason: null
lon: -114.1975595
lat: 47.3850954
eave_height_m: 5.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000345
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000345.py
model_file: models/montana/lake/models-by-gers/68b4f542-be35-4651-bea3-11043b1cb300.gltf
index: models/montana/lake/index.yaml
---

# 99000345 — St. Joseph's Catholic Church

D'Aste Townsite, Moiese, Lake County, Montana.

Status **finished**. GERS `68b4f542-be35-4651-bea3-11043b1cb300`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000345.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- wood frame church, built in 1916; decorative exterior elements are in the Craftsman Style
- walls are embellished with clapboards of alternating narrow and wide exposure. The rafter tails are exposed and massive, decorative braces appear in the front gable end
- front gable is stucco relieved by stickwork
- main body is rectangular in plan with a north-south orientation and a front-facing gable roof. A sacristy is located across the north end (rear)
- low hipped roof of the sacristy attaches to the main body below the peak of the gable. A steep three-sided hip which creates an interior apse interrupts the roof of the wing in the center against the gable end
- In 1942, a simple gable-front vestibule was added to protect the front doors. It is sided with clapboard and has matching braces

## Gaps

- Match provisional/low-confidence in manifest; footprint plan (nave + wider north sacristy + south vestibule) agrees strongly with text/photos, so model is rooted in its bounds, but coordinator should confirm polygon identity before map placement.
- No Overture height and no dimensions in text; nave eave 4.15 m, ridge 7.45 m, sacristy eave 3.05 m/hip 4.55 m inferred from photo proportions (door/window scale). Vestibule recentered on nave axis (ML polygon offset east).
- Wall color light cream/white from B/W photos; roof asphalt gray (snow-covered in photos); stickwork/braces/battered trim simplified as geometry.
- Sacristy side grouped-casement counts from photos pp.3/5 (3-light groups); apse three-sided hip simplified; outhouse not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
