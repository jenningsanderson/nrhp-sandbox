---
nrhp_ref: '100007638'
nrhp_refs_all:
- '100007638'
name: State Library of Oregon
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 250 Winter St. NE
gers_id: 0ed20dfe-7cf2-4cbb-a886-f6596565819b
status: finished
publishable: true
held_reason: null
lon: -123.03096596842106
lat: 44.93983964210526
eave_height_m: 16.5
total_height_m: 19.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007638
  review: pipeline/manual-review/100007638-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable (substitute source labelled) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007638.py
model_file: models/oregon/marion/models-by-gers/0ed20dfe-7cf2-4cbb-a886-f6596565819b.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03096596842106
  lat: 44.93983964210526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000001814bcd7ffc15ec01d7f5825477846400c21e7fdffc15ec0f447629346784640b6d6bc4ffac15ec09074bcb8437846401b43a5b6f9c15ec06503441c46784640aaa16879f9c15ec0771211fe45784640f23c5d82f8c15ec03f6370de49784640937cdb02f8c15ec00f63d2df4b78464040dd4081f7c15ec0855feae74d784640fff04e99f6c15ec0068eba8c51784640f31483d1f6c15ec0a18092a751784640cfe27b35f6c15ec0c308861854784640d303d5f5fac15ec04599b278567846409789c7eafbc15ec0bc9b02f456784640babbce86fcc15ec099130f8354784640c01ce2c4fcc15ec0870442a154784640f46beba7ffc15ec00ac6771849784640718dcf64ffc15ec0c9d6e9f648784640ddfb0a88ffc15ec02222eb5f487846401814bcd7ffc15ec01d7f582547784640
  bbox:
  - -123.0312495
  - 44.9395667
  - -123.0306524
  - 44.9401536
  index_anchor_offset_m: 0.94
---

# 100007638 — State Library of Oregon

250 Winter St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `0ed20dfe-7cf2-4cbb-a886-f6596565819b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007638.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination photos not viewed (no cache; substitute text only) - window counts per facade from text (7 east/5 south/5 north sets) approximated by edge length; seal/carving simplified; Overture heightM 11.65 contradicted by text 54ft parapet, text adopted

## Judge / review summary

Review verdicts: Verdict: **publishable (substitute source labelled) independentReview: recorded (separate agent)
