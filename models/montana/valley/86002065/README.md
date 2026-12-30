---
nrhp_ref: '86002065'
nrhp_refs_all:
- '86002065'
name: School
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: N. Missouri Ave.
gers_id: 25efdd6a-6df2-439f-9434-6ca0d8c03c38
status: finished
publishable: true
held_reason: null
lon: -106.4491088
lat: 48.00991984444445
eave_height_m: 3.9
total_height_m: 9.31
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002065
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 31.6x19.8m irregular area343 consistent with school+two additions merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to
    conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script
    pipeline/manual/86002065.py rooted in Overture footprint/GERS, no generic generator, no photo textures.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002065.py
model_file: models/montana/valley/models-by-gers/25efdd6a-6df2-439f-9434-6ca0d8c03c38.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.4491088
  lat: 48.00991984444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000f23279b9be9c5ac03b84961a46014840f27794efbe9c5ac0714fa10447014840fca6b052c19c5ac0710d2208460148405c847357c09c5ac0f62bf8c84101484063c0481ebe9c5ac05576b0b442014840b1d0bd3dbe9c5ac0ae31433e43014840b3dfc95dba9c5ac08fe44dd9440148403b4d0b03bb9c5ac0e77f03a447014840f23279b9be9c5ac03b84961a46014840
  bbox:
  - -106.4492995
  - 48.0098201
  - -106.4488749
  - 48.0099988
  index_anchor_offset_m: 33.28
---

# 86002065 — School

N. Missouri Ave., Fort Peck, Valley County, Montana.

Status **finished**. GERS `25efdd6a-6df2-439f-9434-6ca0d8c03c38`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 31.6x19.8m irregular area343 consistent with school+two additions merged

## Gaps

- Footprint irregular merged main+additions; roof blocks composed within envelope, exact addition seams undocumented
- Entry projection extends south of composed main block
- Paint color from B/W photos inferred dark

## Judge / review summary

Review verdicts: Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/86002065.py rooted in Overture footprint/GERS, no generic generator, no photo textures. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002065 manual model review**

Verdict: publishable. Nomination Text+Photos fetched cache-first to conflation/batch2/cache/, pdftotext read, photo pages rendered pdftoppm and viewed. Bespoke script pipeline/manual/86002065.py rooted in Overture footprint/GERS, no generic generator, no photo textures.

Swiss Chalet school long siding block cupola timbered entry sealed window band + addition wing. Render1 north view hid entry; south azimuth render2 shows entry/cupola. Irregular merged footprint composed, labeled.

Iterations: 2 (render1 viewed vs nomination photos, largest discrepancies fixed, render2 viewed). Painter-sort artifacts in PNG are renderer, not glTF geometry.

Independent review tranche 2 (reviewer did not sculpt; cache nomination text re-read, photo pages + render2 viewed, largest discrepancies fixed, script rerun arg 3, render3 viewed and iterated): publishable. Entry + sealed-window band relocated onto actual diagonal south wall segment with matching yaw (were floating inside/off wall), addition windows relocated onto diagonal east wall (north row removed), cupola enlarged with louver faces + stepped pyramidal cap, addition ridge lowered. Remaining: merged footprint seams undocumented, paint inferred from B/W. Iterations: 3.
