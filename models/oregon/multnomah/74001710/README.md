---
nrhp_ref: '74001710'
nrhp_refs_all:
- '74001710'
name: Portland Art Museum
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1219 SW Park Ave.
gers_id: 11d1e038-09de-4fc0-b36e-bd0e3dcf95fa
status: finished
publishable: true
held_reason: null
lon: -122.68365455357143
lat: 45.51630124285714
eave_height_m: 8.4
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001710.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001710.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001710
  review: pipeline/manual-review/74001710-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Whole-block museum complex footprint; nominated wings + later additions inseparable
    in footprint
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable as whole-complex model, complex/mismatch flagged
    (not held). Script `pipeline/manual/74001710.py`, renders render1/render2/render3. independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001710.py
model_file: models/oregon/multnomah/models-by-gers/11d1e038-09de-4fc0-b36e-bd0e3dcf95fa.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68365455357143
  lat: 45.51630124285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001c000000c149e4ccc0ab5ec0afcc5b751dc246405a8f0c83c3ab5ec067d2a6ea1ec246403024cc59c4ab5ec0a49aa3d81bc24640a840c120c4ab5ec0b6a970ba1bc246402af1ca3fc4ab5ec0a5e25a481bc24640e9746a78c4ab5ec093d38d661bc24640546ddc07c5ab5ec03519445a19c246409bee2bc5c4ab5ec035eb313619c24640ddddb9e6c4ab5ec0bee8e1ba18c24640009d9328c5ab5ec029571dde18c2464047d38f3cc6ab5ec055cecded14c24640bec172dfc5ab5ec072e778bb14c24640ee8a2a0dc6ab5ec055ba601514c24640187d0569c6ab5ec00d22084614c24640b8e45d9ac7ab5ec0a54fabe80fc246409ea74b10bfab5ec048591a530bc24640da041896bfab5ec0540d0c6a09c24640284c7386bdab5ec0d21a834e08c2464005aadac9bbab5ec0f9af62a70ec24640e2a5e551bbab5ec03410cb660ec246404d767d30baab5ec056c0988812c246406b7583b2baab5ec097dd38ce12c246400d175eeeb8ab5ec017a4744419c2464077f28ef8baab5ec04698a25c1ac246409a52a8b8bbab5ec01277ab9d17c24640870f913fbdab5ec06b8e626f18c24640588e9081bcab5ec0f8b2a3271bc24640c149e4ccc0ab5ec0afcc5b751dc24640
  bbox:
  - -122.6840578
  - 45.5158785
  - -122.6831623
  - 45.5165685
  index_anchor_offset_m: 9.37
---

# 74001710 — Portland Art Museum

1219 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `11d1e038-09de-4fc0-b36e-bd0e3dcf95fa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001710.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Whole-block museum complex footprint; nominated wings + later additions inseparable in footprint

## Gaps

- COMPLEX: footprint is entire current museum block incl. Madison and any post-1974 infill; wings cannot be separated from footprint, modelled as one brick mass with monitors - later fabric not distinguished
- Only one exterior nomination photo (NE); south/west openings from text description, counts estimated
- Sculpture courts (internal/open) not cut into footprint mass

## Judge / review summary

Review verdicts: Verdict: publishable as whole-complex model, complex/mismatch flagged (not held). Script `pipeline/manual/74001710.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
