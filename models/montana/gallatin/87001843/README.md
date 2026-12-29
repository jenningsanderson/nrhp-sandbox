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
lon: -111.0311053
lat: 45.6791555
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
