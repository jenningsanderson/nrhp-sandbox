---
nrhp_ref: '100002362'
nrhp_refs_all:
- '100002362'
name: Federal Building and US Post Office-Bozeman
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 10 E. Babcock St.
gers_id: 2f054f65-0b9e-4421-96e2-8e8c29f09598
status: finished
publishable: true
held_reason: null
lon: -111.03641654545454
lat: 45.67791791818182
eave_height_m: 18.6
total_height_m: 26.52
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002362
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
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002362.py
model_file: models/montana/gallatin/models-by-gers/2f054f65-0b9e-4421-96e2-8e8c29f09598.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03641654545454
  lat: 45.67791791818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 0103000000010000000b000000379490fe4dc25bc0a31f0da7ccd64640c5d5b7825cc25bc0f1ea6690ccd6464012b81a7e5cc25bc03b53e8bcc6d64640373811fd5ac25bc0fa916cbfc6d64640ae9921fa5ac25bc013848659c3d64640816fe4cb55c25bc0e3ffe961c3d646408d90cbc955c25bc03e6bc889c0d646405aacf24e4fc25bc0a3a60293c0d6464019eb76514fc25bc02bf46679c3d64640c6376ff74dc25bc0e932eb7bc3d64640379490fe4dc25bc0a31f0da7ccd64640
  bbox:
  - -111.0368964
  - 45.6777508
  - -111.0360087
  - 45.6781205
  index_anchor_offset_m: 3.16
---

# 100002362 — Federal Building and US Post Office-Bozeman

10 E. Babcock St., Bozeman, Gallatin County, Montana.

Status **finished**. GERS `2f054f65-0b9e-4421-96e2-8e8c29f09598`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002362.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- NO PHOTO: penthouse/screen/solar-array positions and side bay count (5) inferred from text; lettering/seals simplified to bars/discs, no text texture.
- FOOTPRINT MISMATCH: sorting protrusion only x-5.26..25.5 (eastern/central) + SW notch in main mass vs text implying sorting complements both side elevations - built per footprint, flagged.
- Parapet 71ft=21.64m/penthouse 87ft=26.52m per text; Overture 18.6m rejected.
- South main modeled 9 bays over footprint width (text 10 over full width) with unfenestrated end bays; loading platform within footprint southern strip.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
