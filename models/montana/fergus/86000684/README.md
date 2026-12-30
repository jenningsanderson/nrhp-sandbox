---
nrhp_ref: '86000684'
nrhp_refs_all:
- '86000684'
name: US Post Office and Federal Building--Lewistown
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 204 Third Ave. N
gers_id: 635f621d-60fa-46b7-ab20-748b8957793d
status: finished
publishable: true
held_reason: null
lon: -109.42678345714286
lat: 47.06527662857143
eave_height_m: 9.0
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000684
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
  footprint_mismatch: 'MAJOR depth truncation: Overture footprint is 27.4 x 7.9 m; length fits the 7-bay
    NE front but 7.9 m cannot hold the 3-bay end facades/workroom in text+photos. Model front plane sits
    on footprint NE edge, depth extended to 12.0 m SW beyond footprint.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000684.py
model_file: models/montana/fergus/models-by-gers/635f621d-60fa-46b7-ab20-748b8957793d.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.42678345714286
  lat: 47.06527662857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000000d99e1f54f5b5bc00db6c7c15b884740b21996f5515b5bc0ac17e87f5e88474011c07229535b5bc04ee7d4df5c88474024624a24515b5bc00789fe1a5a8847406c76a4fa4e5b5bc04a84fc2257884740d82f33c74d5b5bc0a9b40fc3588847400d99e1f54f5b5bc00db6c7c15b884740
  bbox:
  - -109.4269508
  - 47.0651592
  - -109.4266222
  - 47.0653839
  index_anchor_offset_m: 0.64
---

# 86000684 — US Post Office and Federal Building--Lewistown

204 Third Ave. N, Lewistown, Fergus County, Montana.

Status **finished**. GERS `635f621d-60fa-46b7-ab20-748b8957793d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000684.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story in height, strongly horizontal in elevation
- low metal-clad hipped roof, which rises from behind a solid brick parapet
- red brick and white terra cotta facing the exterior
- single-bayed end wings
- centered entry section
- Engaged fluted columns with Ionic capitals, triangular pediment and dentil molding

## Footprint mismatch

MAJOR depth truncation: Overture footprint is 27.4 x 7.9 m; length fits the 7-bay NE front but 7.9 m cannot hold the 3-bay end facades/workroom in text+photos. Model front plane sits on footprint NE edge, depth extended to 12.0 m SW beyond footprint.

## Gaps

- Footprint depth truncated (see footprintMismatch); 12.0 m model depth is evidence-based estimate, not surveyed.
- Hip roof reads flatter in render than photo; lowered/inset in iteration 2 but slope shading is uniform.
- Interior, flagpole and light standards not modeled; gold frieze lettering not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
