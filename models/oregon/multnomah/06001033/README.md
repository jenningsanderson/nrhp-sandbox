---
nrhp_ref: '06001033'
nrhp_refs_all:
- '06001033'
name: Sellwood Branch YMCA
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1436 SE Spokane St.
gers_id: dbacabf5-e757-4800-8cc6-fbc1d5d66c76
status: finished
publishable: true
held_reason: null
lon: -122.6512552875
lat: 45.4647826625
eave_height_m: 7.7
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001033
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06001033.py
model_file: models/oregon/multnomah/models-by-gers/dbacabf5-e757-4800-8cc6-fbc1d5d66c76.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6512552875
  lat: 45.4647826625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000000dfd135caca95ec0d9c3a8b57abb46402bffb517aca95ec080c05ebc7abb464025fac621aca95ec0f819170e84bb4640e8001cd6afa95ec0bc5d8a0684bb46400b64d1cfafa95ec02a9cee867ebb4640a0dbf060b0a95ec096dc17867ebb4640b81dbf5cb0a95ec01b8524b37abb46400dfd135caca95ec0d9c3a8b57abb4640
  bbox:
  - -122.6513903
  - 45.464682
  - -122.6511287
  - 45.4649675
  index_anchor_offset_m: 11.1
---

# 06001033 — Sellwood Branch YMCA

1436 SE Spokane St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `dbacabf5-e757-4800-8cc6-fbc1d5d66c76`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001033.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- R
- e
- a
- r
-  
- g
- y
- m
- /
- p
- o
- o
- l
-  
- s
- e
- c
- t
- i
- o
- n
-  
- f
- e
- n
- e
- s
- t
- r
- a
- t
- i
- o
- n
-  
- s
- i
- m
- p
- l
- i
- f
- i
- e
- d
- ;
-  
- q
- u
- e
- u
- e
-  
- h
- e
- i
- g
- h
- t
-  
- 6
- .
- 5
- m
-  
- b
- e
- l
- o
- w
-  
- r
- i
- d
- g
- e
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sellwood Branch YMCA (06001033) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `dbacabf5-e757-4800-8cc6-fbc1d5d66c76`
- Script: `pipeline/manual/06001033.py`
- Packet: `models/oregon/by-gers/dbacabf5-e757-4800-8cc6-fbc1d5d66c76/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001033.pdf cache conflation/oregon/cache/06001033-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001033.pdf cache conflation/oregon/cache/06001033-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/06001033 

### Evidence read/viewed
Sec7+photos: 2.5-story weatherboard 60x100ft, low pitched roof wide eaves, large dormers, 5-bay north front with paired tall 6/1 sash flanking recessed entry, paired 2nd windows, belt courses, 4-bay east/west sides.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Rear gym/pool section fenestration simplified; queue height 6.5m below ridge.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: large dormers named in Sec.7 were tiny against the low hip roof; added two large front dormers.
- Iteration: fix applied in `pipeline/manual/06001033.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
