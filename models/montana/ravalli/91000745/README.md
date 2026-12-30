---
nrhp_ref: '91000745'
nrhp_refs_all:
- '91000745'
name: Harrington, Rose, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 3709 East Side Hwy.
gers_id: f1031b59-6cf6-41c3-8c7e-3c2e4edbf941
status: finished
publishable: true
held_reason: null
lon: -114.08428424444443
lat: 46.512984655555556
eave_height_m: 3.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000745.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000745.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000745
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2;
    independent judge pending coordinator)'
sculpt: sculpt.py
source_script: pipeline/manual/91000745.py
model_file: models/montana/ravalli/models-by-gers/f1031b59-6cf6-41c3-8c7e-3c2e4edbf941.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08428424444443
  lat: 46.512984655555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000b509e69e64855cc0c6980524ab4147409677d50366855cc0370c303dab4147402b4eb51666855cc0804e9c37a94147409cc47b6965855cc05cd4dd2ba9414740d897118365855cc0a530ef71a641474068fc0cb963855cc08dc00e52a641474009afb89363855cc032c5c14aaa414740266607a664855cc0fc3b365daa414740b509e69e64855cc0c6980524ab414740
  bbox:
  - -114.084356
  - 46.5128882
  - -114.0842027
  - 46.5130383
  index_anchor_offset_m: 2.41
---

# 91000745 — Harrington, Rose, House

3709 East Side Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f1031b59-6cf6-41c3-8c7e-3c2e4edbf941`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000745.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Craftsman side-gable, front gable porch, shed dormer 4 single-light
- massive round cobble pillars on low cobble wall, half-pillars flanking steps
- central entrance flanked 12-over-24 cottage windows, shingle lower/clapboard upper

## Gaps

- R
- e
- a
- r
-  
- e
- n
- c
- l
- o
- s
- e
- d
-  
- p
- o
- r
- c
- h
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
- c
- o
- l
- o
- u
- r
- s
-  
- i
- n
- f
- e
- r
- r
- e
- d
-  
- (
- B
- &
- W
-  
- p
- h
- o
- t
- o
- )
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000745 — Harrington, Rose, House, Stevensville**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: Westmost of 3709/3713/3717 trio; modern 4045 Eastside Hwy address inside footprint, sequential with 4051/4057 east. NRHP point 11.4m. Score 55, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS f1031b59-6cf6-41c3-8c7e-3c2e4edbf941 verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): Craftsman side-gable, front gable porch, shed dormer 4 single-light; massive round cobble pillars on low cobble wall, half-pillars flanking steps; central entrance flanked 12-over-24 cottage windows, shingle lower/clapboard upper.
Cache: .cache-nrhp-text/91000745.pdf, .cache-nrhp-photos/91000745.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: Rear enclosed porch simplified; colours inferred (B&W photo). Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/91000745.py; models/montana/ravalli/models-by-gers/f1031b59-6cf6-41c3-8c7e-3c2e4edbf941.gltf (93067 bytes, sha256 7516fca89e5a43bbb6cc6b41464abd0d4a71c58445ac3e07f9777e408d97d5f7, 590 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3.5, openings 3.5, features 3.5, materials 4, footprint fit 4. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Shed dormer face moved south and 4 windows raised clear of porch/main roofs with sloped dormer roof; porch gable lowered; steps between half-pillars at porch front; darker wall per photo.
Render3: render3. Model 91345 bytes, sha256 b34ed749f5f900690f3df0c21537ea1865bf256a55ed73c33602744d4b7e011f, 580 tris, iterations=3, reviewer=independent-judge.
