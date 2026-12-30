---
nrhp_ref: '87001244'
nrhp_refs_all:
- '87001244'
name: Methodist Episcopal Church and Parsonage
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 220 W. Broadway
gers_id: 2fac5921-9178-4029-b227-bba260437af8
status: finished
publishable: true
held_reason: null
lon: -108.91675598571429
lat: 45.295428199999996
eave_height_m: 5.2
total_height_m: 14.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001244
  review: pipeline/manual-review/87001244-REVIEW.md
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED
    (no JUDGE.md, no rubric scores). Status field is separate.
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north);
    parsonage separate and unmatched.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001244.py
model_file: models/montana/carbon/models-by-gers/2fac5921-9178-4029-b227-bba260437af8.gltf
index: models/montana/carbon/index.yaml
anchor:
  lon: -108.91675598571429
  lat: 45.295428199999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000007912c770ab3a5bc05b9b21b0cda546406df1df72ab3a5bc0b37e8eeacfa54640491bfd1eab3a5bc0b37e8eeacfa5464091f87024ab3a5bc063e30ba4d5a546405935632cae3a5bc0e665039fd5a546401e79d624ae3a5bc0de1d19abcda546407912c770ab3a5bc05b9b21b0cda54640
  bbox:
  - -108.9168807
  - 45.295339
  - -108.9166944
  - 45.2955823
  index_anchor_offset_m: 29.68
---

# 87001244 — Methodist Episcopal Church and Parsonage

220 W. Broadway, Bridger, Carbon County, Montana.

Status **finished**. GERS `2fac5921-9178-4029-b227-bba260437af8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001244.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north); parsonage separate and unmatched.

## Gaps

- Parsonage (2nd contributing building, 896sqft enclosed-porch house) not in matched footprint, not modelled - complex flagged, matched building only; tower exact corner inferred from photos/footprint notch; ramp rail approximated level

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
