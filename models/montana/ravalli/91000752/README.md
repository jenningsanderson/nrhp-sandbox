---
nrhp_ref: '91000752'
nrhp_refs_all:
- '91000752'
name: May, Harry, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 526 Third St.
gers_id: 93110b1b-7f37-4ffc-95d4-4ad934a78867
status: finished
publishable: true
held_reason: null
lon: -114.085202
lat: 46.5094145
eave_height_m: 3.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000752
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
source_script: pipeline/manual/91000752.py
model_file: models/montana/ravalli/models-by-gers/93110b1b-7f37-4ffc-95d4-4ad934a78867.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.085202
  lat: 46.5094145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000dcaada2475855cc0ff53bb70314147404e55eb0e73855cc04015376e31414740fb56900b73855cc0f6e0ffd8354147404234041173855cc0f6e0ffd835414740e314c20f73855cc084f1d3b837414740f4eca82075855cc0433058bb37414740dcaada2475855cc0ff53bb7031414740
  bbox:
  - -114.0852749
  - 46.509321
  - -114.0851468
  - 46.5095133
  index_anchor_offset_m: 0.74
---

# 91000752 — May, Harry, House

526 Third St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `93110b1b-7f37-4ffc-95d4-4ad934a78867`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000752.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1.5st rectangular steep hip roof, red brick lower, hipped dormers
- full-width S porch Tuscan columns battered piers, leaded wreath window
- N oversized dormer five 1/1, E panelled bay, W five-sided bay

## Gaps

- C
- a
- r
- r
- i
- a
- g
- e
-  
- h
- o
- u
- s
- e
-  
- N
- W
-  
- n
- o
- t
-  
- i
- n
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
- ,
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- e
- d
- ;
-  
- d
- e
- e
- p
-  
- r
- e
- c
- t
- a
- n
- g
- l
- e
-  
- r
- o
- o
- t
- e
- d
-  
- a
- s
- -
- i
- s
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000752 — May, Harry, House, Stevensville**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: 526 East 3rd address point inside 9.8x21.2m rectangular footprint; 524 in merged western candidate a9fc057c rejected. NRHP point 7.5m. Score 70, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS 93110b1b-7f37-4ffc-95d4-4ad934a78867 verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): 1.5st rectangular steep hip roof, red brick lower, hipped dormers; full-width S porch Tuscan columns battered piers, leaded wreath window; N oversized dormer five 1/1, E panelled bay, W five-sided bay.
Cache: .cache-nrhp-text/91000752.pdf, .cache-nrhp-photos/91000752.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: Carriage house NW not in footprint, not modeled; deep rectangle rooted as-is. Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/91000752.py; models/montana/ravalli/models-by-gers/93110b1b-7f37-4ffc-95d4-4ad934a78867.gltf (309555 bytes, sha256 36c3e49f49ba6c6cf5fddc2fd8d24ad6d65666a9fb3d91a058fd710ae4f0420f, 2094 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3.5, openings 3.5, features 3.5, materials 4, footprint fit 3.5. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: E/W bays and block chimneys pulled inside 9.8m footprint rectangle; S dormer moved south with paired 2/2 windows clear of hip slope, dormer windows enlarged; ridge 8.6->8.2; wreath window clear of column.
Render3: render3. Model 300939 bytes, sha256 a9f3262b3ea98215190abeb691bbf539b11b76f433b9387984ce7c05df46d432, 2034 tris, iterations=3, reviewer=independent-judge.
