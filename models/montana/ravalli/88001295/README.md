---
nrhp_ref: '88001295'
nrhp_refs_all:
- '88001295'
name: Pine Apartments
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 804 S. Fourth St.
gers_id: d9a37d6b-1d29-4fb6-8140-3fe023f004c1
status: finished
publishable: true
held_reason: null
lon: -114.15869872727272
lat: 46.23898449090909
eave_height_m: 3.5
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001295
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
source_script: pipeline/manual/88001295.py
model_file: models/montana/ravalli/models-by-gers/d9a37d6b-1d29-4fb6-8140-3fe023f004c1.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.15869872727272
  lat: 46.23898449090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000001bbad91f288a5cc07ce24a87981e474038b3a72e2a8a5cc04d028a47981e4740fcb1fff0298a5cc096ee096d941e4740dacde737278a5cc0bac4ecc0941e47404b411251278a5cc0363cbd52961e4740aaea8abe278a5cc07e022846961e4740ce6449ca278a5cc00ca36a05971e4740453c235b278a5cc0599cd612971e47407bf3c06c278a5cc047cf882d981e4740aa5db818288a5cc0be199018981e47401bbad91f288a5cc07ce24a87981e4740
  bbox:
  - -114.1588246
  - 46.2389046
  - -114.1586437
  - 46.2390298
  index_anchor_offset_m: 3.59
---

# 88001295 — Pine Apartments

804 S. Fourth St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `d9a37d6b-1d29-4fb6-8140-3fe023f004c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001295.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- moderne stucco, flat roof, completely symmetrical centre entry
- second floor set back with centre projection, 3/1 pairs + centre single
- multi-lite fixed front windows, two chimneys, 3-riser steps iron railing

## Gaps

- C
- o
- n
- t
- r
- i
- b
- u
- t
- i
- n
- g
-  
- 5
- -
- b
- a
- y
-  
- g
- a
- r
- a
- g
- e
-  
- r
- e
- a
- r
-  
- a
- l
- l
- e
- y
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
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001295 — Pine Apartments, Hamilton**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: 804A-E S 4th address points inside footprint (Overture addresses 2026-12-16.0); 800 address in northern candidate 643becb8 rejected as neighbor. Distance NRHP point to footprint 13.7m. Score 70, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS d9a37d6b-1d29-4fb6-8140-3fe023f004c1 verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): moderne stucco, flat roof, completely symmetrical centre entry; second floor set back with centre projection, 3/1 pairs + centre single; multi-lite fixed front windows, two chimneys, 3-riser steps iron railing.
Cache: .cache-nrhp-text/88001295.pdf, .cache-nrhp-photos/88001295.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: Contributing 5-bay garage rear alley not in footprint, not modeled. Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/88001295.py; models/montana/ravalli/models-by-gers/d9a37d6b-1d29-4fb6-8140-3fe023f004c1.gltf (93540 bytes, sha256 bf62d6b0ff4f633e6da4ac51f9aab4fe91a02bc2a3c3920c171429f34cd8fbce, 612 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3.5, openings 4, features 3.5, materials 4, footprint fit 3.5. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Centre projection now runs both floors with entry/steps/plaque/centre-single on its face (entry was buried behind 1st-floor projection); 2nd-floor setback shallowed; flat-roof colour lightened.
Render3: render3. Model 92990 bytes, sha256 6379d0621c1aae369a2e0809ff0ae2752e9b3c67a610b787feb466c999c8fe17, 608 tris, iterations=3, reviewer=independent-judge.
