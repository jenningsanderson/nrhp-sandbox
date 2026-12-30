---
nrhp_ref: '100011024'
nrhp_refs_all:
- '100011024'
name: Manley’s General Store
state: montana
county: Fergus
county_slug: fergus
city: Garneill
address: 42 Garneill Road
gers_id: fec2b6ee-848f-4724-aa88-24203df92dca
status: finished
publishable: true
held_reason: null
lon: -109.75023048
lat: 46.750802199999995
eave_height_m: 4.09
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011024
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
  footprint_mismatch: 'Minor: Overture rectangle 7.5x15.2m fits store massing; chamfered corner entrance
    cut into SE front corner is not in polygon; 1947 rear kitchen addition lies outside footprint and
    is modeled beyond it (flagged).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100011024.py
model_file: models/montana/fergus/models-by-gers/fec2b6ee-848f-4724-aa88-24203df92dca.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.75023048
  lat: 46.750802199999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000e624ef7703705bc027a7d13f1c6047402dfc2a0a05705bc0392c68b51b604740bca2a53c04705bc03c9a345717604740402bd5aa02705bc0bed474e217604740e624ef7703705bc027a7d13f1c604740
  bbox:
  - -109.7503076
  - 46.7507123
  - -109.7501628
  - 46.7508621
  index_anchor_offset_m: 1.69
---

# 100011024 — Manley’s General Store

42 Garneill Road, Garneill, Fergus County, Montana.

Status **finished**. GERS `fec2b6ee-848f-4724-aa88-24203df92dca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011024.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Brick triangles decorate the cornice (roof line), and a corner entrance welcomes passersby from two directions
- Natural light streams in through large plate-glass windows
- Canadian immigrant William S. Manley hired his brother David, a brick mason, to construct this store in 1910
- In 1947, the club added a kitchen
- rectangular brick building has served the community as a general store, post office, and community hall

## Footprint mismatch

Minor: Overture rectangle 7.5x15.2m fits store massing; chamfered corner entrance cut into SE front corner is not in polygon; 1947 rear kitchen addition lies outside footprint and is modeled beyond it (flagged).

## Gaps

- NPS Text+Photos PDFs not digitized ('Unknown Asset' PNG both); sculpted from Historic Montana 3703 nomination facade photo + secondary text, labeled - no nomination Section 7 read
- Ghost-sign lettering omitted (blank panel); deck porch modeled as seen ca.2023, date/originality unknown
- 1947 kitchen addition modeled small at rear outside Overture footprint; exact form/footprint unseen (gable + wood cladding in photo background only)
- NW side and rear windows inferred (unseen); heights parapet 5.8/eave 4.6 by photo proportion vs ML 6.02/4.09

## Judge / review summary

_No judge/review summary recorded in index.yaml._
