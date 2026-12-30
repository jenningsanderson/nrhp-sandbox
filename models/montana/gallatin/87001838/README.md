---
nrhp_ref: '87001838'
nrhp_refs_all:
- '87001838'
name: Spieth Houses - 204 N. Bozeman
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 204 N. Bozeman
gers_id: f7702b83-6619-4cbe-a67f-952fb06aed82
status: finished
publishable: true
held_reason: null
lon: -111.03385866
lat: 45.681661580000004
eave_height_m: 4.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001838
  review: pipeline/manual-review/87001838-REVIEW.md
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Legacy review verdict publishable recorded in judge_summary; no rubric scores and no JUDGE.md,
    so sculpting package verdict is UNJUDGED. Status field is separate.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: Footprint 8.3x14.5 m rectangle; porch sculpted proud S/W.
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable, two GERS models (contributing=2), assumptive
    flagged'
sculpt: sculpt.py
source_script: pipeline/manual/87001838.py
model_file: models/montana/gallatin/models-by-gers/f7702b83-6619-4cbe-a67f-952fb06aed82.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.03385866
  lat: 45.681661580000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/gallatin-churn/phase1.json
  footprint_wkb_hex: 01030000000100000005000000de921cb02bc25bc06fb081be3ed7464086819d5129c25bc06fb081be3ed7464086819d5129c25bc00dc4b29943d74640de921cb02bc25bc00dc4b29943d74640de921cb02bc25bc06fb081be3ed74640
  bbox:
  - -111.0339165
  - 45.6816023
  - -111.0337719
  - 45.6817505
  index_anchor_offset_m: 1.99
---

# 87001838 — Spieth Houses - 204 N. Bozeman

204 N. Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `f7702b83-6619-4cbe-a67f-952fb06aed82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001838.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 204: 1.5-storey rectangular plan, shed wrap porch Doric columns, balustrade, gable overdoor diagonal corner entrance
- shiplap, gable roof asphalt shingles, boxed overhanging eaves, fish-scale gable ends, central brick chimney
- photo p.1 looking N: 204 left/west, gable front, porch wrap

## Footprint mismatch

Footprint 8.3x14.5 m rectangle; porch sculpted proud S/W.

## Gaps

- Canted entrance simplified to diagonal door panel
- Rear T-111 enclosure not modelled

## Judge / review summary

Review verdicts: Verdict: publishable, two GERS models (contributing=2), assumptive flagged

## Additional index entry (same NRHP ref)

- Spieth Houses - 209 E. Lamme, 209 E. Lamme, Bozeman — GERS `40136ad0-4089-4cf5-bb0a-b08f0426b95f`, status finished, model `models/montana/gallatin/models-by-gers/40136ad0-4089-4cf5-bb0a-b08f0426b95f.gltf`. Same `sculpt.py` builds both models; `index.yaml` is authoritative.
