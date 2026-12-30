---
nrhp_ref: 08001324
nrhp_refs_all:
- 08001324
name: Holy Rosary Hospital
state: montana
county: Custer
county_slug: custer
city: Miles City
address: 310 N. Jordan and 2007 Clark St.
gers_id: e881bd00-1ae2-4124-b1b0-27e984a16b16
status: finished
publishable: true
held_reason: null
lon: -105.83512644347826
lat: 46.411329726086954
eave_height_m: 7.79
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001324
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM footprint 38.1x41.2m matches combined 1910+annex+chapel plan well; projecting
    west entry bay and porch are not in the polygon and were added from S7/photos, extending ~2.5m west
    of footprint at the entry.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/08001324.py
model_file: models/montana/custer/models-by-gers/e881bd00-1ae2-4124-b1b0-27e984a16b16.gltf
index: models/montana/custer/index.yaml
anchor:
  lon: -105.83512644347826
  lat: 46.411329726086954
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000170000001fa9746671755ac052c2024ea534474013888d6871755ac00adcba9ba734474008814bb670755ac0335b689da7344740911f3bb970755ac097d2e92faa34474013888d6871755ac00213132faa3447400767a66a71755ac0cc3b985eac344740dd578a8972755ac0a2bcea5cac344740dd578a8972755ac00dcf0138ac344740b9f1385673755ac0e34f5436ac344740b9f1385673755ac04fbe8f59ac344740536baba374755ac0907f0b57ac344740e20e8a9c74755ac094b1906fa53447405326906d74755ac094b1906fa53447402aa7e26b74755ac07714e7a8a33447405d667d6f78755ac0a69883a0a33447400a68226c78755ac07ec9213da03447402b2680ac71755ac03703b749a03447402b2680ac71755ac0b452ad2aa03447409db6eb4a70755ac07391312da0344740c735994c70755ac09b66cb03a234474013cda89e71755ac0dd274701a234474067cb03a271755ac0bd022c4da53447401fa9746671755ac052c2024ea5344740
  bbox:
  - -105.8354758
  - 46.4111379
  - -105.8349788
  - 46.4115103
  index_anchor_offset_m: 1.42
---

# 08001324 — Holy Rosary Hospital

310 N. Jordan and 2007 Clark St., Miles City, Custer County, Montana.

Status **finished**. GERS `e881bd00-1ae2-4124-b1b0-27e984a16b16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08001324.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- original, "I"-shaped 1910 hospital features a large "L"-shaped historic addition built in 1922
- two stories, plus an attic and full daylight basement
- hipped roof with wide eaves supported by decoratively-carved rafter tails
- Green asphalt shingles cover the roof
- Mission-style curvilinear parapet rises across the entry bay
- 1922 annex is three full stories, plus a full daylight basement, and features a flat roof

## Footprint mismatch

Minor: OSM footprint 38.1x41.2m matches combined 1910+annex+chapel plan well; projecting west entry bay and porch are not in the polygon and were added from S7/photos, extending ~2.5m west of footprint at the entry.

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed embedded in Text PDF pp.18-28.
- Manifest match confidence low/provisional; identity taken as the combined 1910+1922 hospital building as nominated.
- Heights by photo proportion (1910 eave 10.2/ridge 13.6, annex parapet 12.8); Overture ML 7.79m rejected.
- Brick color banding (Hebron vs polychromatic) suggested by trim/quoining only; single wall material.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
