---
nrhp_ref: '91000380'
nrhp_refs_all:
- '91000380'
name: Sullivan, James J., House
state: montana
county: Big Horn
county_slug: big_horn
city: Hardin
address: 220 W. Third St.
gers_id: ba3a2eb3-eeb2-415a-941b-2b11e08275e3
status: finished
publishable: true
held_reason: null
lon: -107.60990442857143
lat: 45.731122557142854
eave_height_m: 3.45
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000380
  review: pipeline/manual-review/91000380-REVIEW.md
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000380.py
model_file: models/montana/big_horn/models-by-gers/ba3a2eb3-eeb2-415a-941b-2b11e08275e3.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.60990442857143
  lat: 45.731122557142854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/big-horn-churn/phase1.json
  footprint_wkb_hex: 010300000001000000070000008ade4ec708e75ac0a859fb9694dd464096ff35c508e75ac00eddec0f94dd464050560c5707e75ac0c616821c94dd4640506d156907e75ac0acdcb01298dd464072f508da09e75ac08f67e1fc97dd464066bd18ca09e75ac0431ec18d94dd46408ade4ec708e75ac0a859fb9694dd4640
  bbox:
  - -107.6099763
  - 45.731081
  - -107.609823
  - 45.7312034
  index_anchor_offset_m: 24.1
---

# 91000380 — Sullivan, James J., House

220 W. Third St., Hardin, Big Horn County, Montana.

Status **finished**. GERS `ba3a2eb3-eeb2-415a-941b-2b11e08275e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000380.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch gable merges into main roof slope
- Trellises/landscaping not modeled
- Rear gambrel basement entry simplified

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/91000380-REVIEW.md`._
