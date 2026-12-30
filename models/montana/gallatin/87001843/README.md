---
nrhp_ref: '87001843'
nrhp_refs_all:
- '87001843'
name: Litening Gas
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 424 E. Main
gers_id: 5cdd6936-6fb5-484a-be35-76ffee441fd8
status: finished
publishable: true
held_reason: null
lon: -111.03115522631579
lat: 45.679131789473686
eave_height_m: 10.43
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001843
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 56.2x17.4m named ''Jacobs Crossing'' is a merged commercial
    block, not the station. Evidence form ~19x9m placed at polygon centre, facade north to E. Main; siting
    unverified.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001843.py
model_file: models/montana/gallatin/models-by-gers/5cdd6936-6fb5-484a-be35-76ffee441fd8.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03115522631579
  lat: 45.679131789473686
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000130000002b40ca3efec15bc04c3d66fbebd64640b1f1aa18f8c15bc0e7012cf2ebd646401c32d417f8c15bc0220038f6ecd6464040225cb7f7c15bc08d4061f5ecd6464081e3d7b4f7c15bc06716574bf0d646402853bb15f8c15bc0fcd52d4cf0d646405df34f15f8c15bc0a2b83e07f1d64640ab0c3e2803c25bc0d86fdc18f1d6464040cc142903c25bc07fceeedaefd646407bfbce8a03c25bc07fceeedaefd646406fdae78c03c25bc01b576d48edd6464046d1031f03c25bc087979647edd64640db90da1f03c25bc04033880fecd646408237a45101c25bc081f4030decd64640b8d7385101c25bc00a34338eecd6464000146dd800c25bc075745c8decd6464000146dd800c25bc0873b72ffecd6464060e05e3efec15bc09f7d40fbecd646402b40ca3efec15bc04c3d66fbebd64640
  bbox:
  - -111.0314667
  - 45.6790755
  - -111.0307438
  - 45.6792327
  index_anchor_offset_m: 4.68
---

# 87001843 — Litening Gas

424 E. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `5cdd6936-6fb5-484a-be35-76ffee441fd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story commercial structure in the Moderne style has a squared-back, oval-shaped plan with a symmetrical facade
- central entrance and metal, multi-paned, curved windows span the central bulge
- central bay is flanked by two, multi-light overhanging door service bays
- rear of the building tapers back from the front to create the illusion of a free standing facade
- large wooden overhanging garage door is set in the center of the rear elevation
- finished in metal porcelain panels and stucco over brick in the rear

## Footprint mismatch

MAJOR: Overture polygon 56.2x17.4m named 'Jacobs Crossing' is a merged commercial block, not the station. Evidence form ~19x9m placed at polygon centre, facade north to E. Main; siting unverified.

## Gaps

- Exact siting/size within merged footprint unverified; ~19x9m by photo proportion
- Sign band modeled without lettering; original 50ft L sign not modeled
- West service bay shown open as in photo; east bay glazed
- Parapet moldings restored as geometry though text says stripe removed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
