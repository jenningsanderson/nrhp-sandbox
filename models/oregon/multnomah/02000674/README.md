---
nrhp_ref: '02000674'
nrhp_refs_all:
- '02000674'
name: Lynch, Matthew J. and Florence, House and Garden
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 337 SW. Kingston Ave.
gers_id: 8570b32f-b7ac-4d16-a688-93e863184499
status: finished
publishable: true
held_reason: null
lon: -122.70705702000001
lat: 45.520959069999996
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000674
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000674.py
model_file: models/oregon/multnomah/models-by-gers/8570b32f-b7ac-4d16-a688-93e863184499.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70705702000001
  lat: 45.520959069999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a00000015aa9b8b3fad5ec0886eac7aafc24640d9322aba3fad5ec08efdd1dcafc2464056c73bd13fad5ec01dfa38e4b0c2464068a2be1b41ad5ec064c0a3d7b0c2464020dc532841ad5ec0410466cfafc2464026b094c041ad5ec0e8001cd6afc24640613e0fa441ad5ec0677627e9abc24640f15a536a40ad5ec03dc967c3abc24640452e38833fad5ec0ef2b20feabc2464015aa9b8b3fad5ec0886eac7aafc24640
  bbox:
  - -122.7071382
  - 45.5208668
  - -122.7070015
  - 45.5210233
  index_anchor_offset_m: 3.66
---

# 02000674 — Lynch, Matthew J. and Florence, House and Garden

337 SW. Kingston Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8570b32f-b7ac-4d16-a688-93e863184499`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000674.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- u
- n
- s
- e
- e
- n
-  
- e
- l
- e
- v
- a
- t
- i
- o
- n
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
- p
- l
- a
- i
- n
- ;
-  
- s
- e
- c
- o
- n
- d
- a
- r
- y
-  
- b
- a
- y
-  
- r
- h
- y
- t
- h
- m
-  
- i
- n
- f
- e
- r
- r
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
- w
- h
- e
- r
- e
-  
- B
- &
- W
- ;
-  
- e
- n
- s
- e
- m
- b
- l
- e
-  
- s
- e
- c
- o
- n
- d
- a
- r
- y
-  
- b
- u
- i
- l
- d
- i
- n
- g
- s
-  
- n
- o
- t
-  
- i
- n
-  
- m
- a
- t
- c
- h
- e
- d
-  
- f
- o
- o
- t
- p
- r
- i
- n
- t
-  
- n
- o
- t
- e
- d
-  
- w
- h
- e
- r
- e
-  
- a
- p
- p
- l
- i
- c
- a
- b
- l
- e

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000674 — Lynch, Matthew J. and Florence, House and Garden, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Colonial Revival side-gabled rectilinear main 51x26ft beveled clapboard wood-shingle medium roof, east formal facade 5 upper 8/8 +4 lower 12/12 shutters, bellcast portico 2 turned columns, south gable-wall chimney, north pergola/sunroom, garage/pergola east (garden separate); photos east elevation, north pergola, entrance, south chimney
Model: eave 6.4 m, total 9.0 m, floors 2, roof gable-side, front azimuth 90, GERS 8570b32f-b7ac-4d16-a688-93e863184499, footprint area 161 m2, queue height 7.3, queue floors 2, score 77.5. Bespoke features: columns_front(b,FRONT,2,3.5,depth=1.7,width_frac=0.2,r=0.3); pediment_front(b,FRONT,3.5,4.3,width_frac=0.24,depth=1.7); porch_front(b,FRONT,0.34,2.0,3.0,3)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: bellcast portico too shallow, south chimney buried; deepened columns, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/02000674.py; models/oregon/by-gers/8570b32f-b7ac-4d16-a688-93e863184499/model.gltf + metadata.json; render1, render2, 02000674-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/02000674-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/02000674-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: classical cornice/entablature line was absent over the five-bay east facade; added the trim cornice band, bellcast portico retained.

Regenerated from bespoke `pipeline/manual/02000674.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
