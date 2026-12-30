---
nrhp_ref: '87001819'
nrhp_refs_all:
- '87001819'
name: Bozeman YMCA
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 6 W. Babcock
gers_id: a5b18019-ba3c-4033-a95e-7c92db9b740b
status: finished
publishable: true
held_reason: null
lon: -111.03749040000001
lat: 45.6779897
eave_height_m: 10.36
total_height_m: 11.96
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001819
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 4
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: L footprint used as-is, split into main block + lower SW wing at the footprint
    notch (interpretation of text+photo); entry canopy/steps project ~1.5m north of footprint as in photo.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001819.py
model_file: models/montana/gallatin/models-by-gers/a5b18019-ba3c-4033-a95e-7c92db9b740b.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03749040000001
  lat: 45.6779897
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 010300000001000000070000002d5a25fd62c25bc02a36e675c4d64640865d6ff662c25bc002e08e26cdd6464090f9804067c25bc0141d6e2ccdd646401998704367c25bc0e6bee666c9d64640e7ab3f1d6ac25bc0cf7c186bc9d64640050a06216ac25bc02431f77fc4d646402d5a25fd62c25bc02a36e675c4d64640
  bbox:
  - -111.0377276
  - 45.6778705
  - -111.0372902
  - 45.6781364
  index_anchor_offset_m: 4.99
---

# 87001819 — Bozeman YMCA

6 W. Babcock, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `a5b18019-ba3c-4033-a95e-7c92db9b740b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001819.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story multi-family residence with a full day-light basement
- five-bay facade is symmetrical
- central 6-paned, wooden front door and six-over-six wooden double-hung windows
- three story wing is attached to the southwest corner
- brick construction is finished in running bond pattern
- flat roof is covered with built-up roofing and features a brick parapet with concrete coping and one offset brick chimney

## Footprint mismatch

Minor: L footprint used as-is, split into main block + lower SW wing at the footprint notch (interpretation of text+photo); entry canopy/steps project ~1.5m north of footprint as in photo.

## Gaps

- Only one nomination photo (north facade looking SW); east/south/west fenestration inferred regular
- SW wing height 8.8m from photo proportion vs text 'three story wing' - lower floor heights assumed
- Sign lettering not modeled (panel only)
- Penthouse size/position approximate from text only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
