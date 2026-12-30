---
nrhp_ref: '00001566'
nrhp_refs_all:
- '00001566'
name: Methodist Episcopal Church
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: 116 Cedar St.
gers_id: 5c42edec-3647-4b58-8ded-75f5b3261573
status: finished
publishable: true
held_reason: null
lon: -111.54975823333332
lat: 45.8932529
eave_height_m: 5.4
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001566
  review: pipeline/manual-review/00001566-REVIEW.md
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
  footprint_mismatch: Footprint 20.4x12.7 m fits rectangular church+tower; tower sculpted at SE within
    footprint.
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (assumptive reassignment flagged).'
sculpt: sculpt.py
source_script: pipeline/manual/00001566.py
model_file: models/montana/gallatin/models-by-gers/5c42edec-3647-4b58-8ded-75f5b3261573.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.54975823333332
  lat: 45.8932529
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000600000013ff66182de35bc0509d58f157f246407099d36531e35bc08021f5e857f24640523b0d6231e35bc0d5cf9b8a54f2464087dba16131e35bc01002f22554f24640f5a0a0142de35bc0e17d552e54f2464013ff66182de35bc0509d58f157f24640
  bbox:
  - -111.54989
  - 45.893193
  - -111.5496265
  - 45.8933088
  index_anchor_offset_m: 0.22
---

# 00001566 — Methodist Episcopal Church

116 Cedar St., Three Forks, Gallatin County, Montana.

Status **finished**. GERS `5c42edec-3647-4b58-8ded-75f5b3261573`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001566.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- brick one-story rectangular Late Gothic Revival, raised concrete foundation, steeply-pitched parapetted cross-gable roof
- large pointed-arch tracery windows gable ends north/east/south; massive Norman bell tower south side of east facade, stepped parapet, corner buttresses
- tower shortened 20 ft after 1925 earthquake; sanctuary 32x32 ft, 30 ft ceiling
- photos pp.1,3,5,7 viewed: quake damage, original tower, current east front, south elevation

## Footprint mismatch

Footprint 20.4x12.7 m fits rectangular church+tower; tower sculpted at SE within footprint.

## Gaps

- Overture ML height 5.0 m rejected; eave/ridge/tower by photo proportion + 30 ft ceiling
- 1957 west annex separate GERS, excluded
- Tracery simplified to mullion bars; stained glass not textured

## Judge / review summary

Review verdicts: Verdict: publishable (assumptive reassignment flagged).
