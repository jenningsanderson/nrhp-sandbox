---
nrhp_ref: '88001292'
nrhp_refs_all:
- '88001292'
name: Foye Rental Houses
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 819 and 821 N. Fourth
gers_id: 7b37e808-4f4a-4416-925e-cd92d183feb8
status: finished
publishable: true
held_reason: null
lon: -114.16177565714285
lat: 46.25443691428571
eave_height_m: 5.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001292
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2;
    independent judge pending coordinator)'
sculpt: sculpt.py
source_script: pipeline/manual/88001292.py
model_file: models/montana/ravalli/models-by-gers/7b37e808-4f4a-4416-925e-cd92d183feb8.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.16177565714285
  lat: 46.25443691428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000001f6fa8ce598a5cc007342262942047407e12e9c85b8a5cc08a8807399420474019a99c9b5b8a5cc051966b1b90204740d8a5a1a15a8a5cc0da4b643090204740efd0668b5a8a5cc0e1cc542d8e204740d230218b598a5cc06a824d428e2047401f6fa8ce598a5cc00734226294204740
  bbox:
  - -114.1618521
  - 46.2543389
  - -114.1617153
  - 46.2545283
  index_anchor_offset_m: 0.93
---

# 88001292 — Foye Rental Houses

819 and 821 N. Fourth, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `7b37e808-4f4a-4416-925e-cd92d183feb8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001292.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 819: one and one half story wood frame, steep pitched gable, drop lap siding, projecting shed south, 2/2 double hungs
- 821: two-story wood frame, gable roof, large shed north, low shed west, square gable windows, corbeled brick chimney centre
- contributing buildings: 2

## Gaps

- M
- e
- r
- g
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
- c
- o
- n
- t
- a
- i
- n
- s
-  
- b
- o
- t
- h
-  
- h
- o
- u
- s
- e
- s
- ;
-  
- s
- p
- l
- i
- t
-  
- a
- t
-  
- y
- ~
- 0
-  
- i
- n
- f
- e
- r
- r
- e
- d
- .
-  
- U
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
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001292 — Foye Rental Houses, Hamilton**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: Nearest 17.7m <=25m + N 4th St road; west-side odd-number sequence north of 801 N 4th address point; 10.5x20.9m polygon merges both contributing houses (819 S 1.5st + 821 N 2st). Rejected afc3ee8c (contains/adjacent 801) and 2d7c0f4b (small rear/shed). ASSUMPTIVE flagged. Score 28.8, assumptive=True. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS 7b37e808-4f4a-4416-925e-cd92d183feb8 verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): 819: one and one half story wood frame, steep pitched gable, drop lap siding, projecting shed south, 2/2 double hungs; 821: two-story wood frame, gable roof, large shed north, low shed west, square gable windows, corbeled brick chimney centre; contributing buildings: 2.
Cache: .cache-nrhp-text/88001292.pdf, .cache-nrhp-photos/88001292.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: Merged footprint contains both houses; split at y~0 inferred. Unseen elevations inferred. Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/88001292.py; models/montana/ravalli/models-by-gers/7b37e808-4f4a-4416-925e-cd92d183feb8.gltf (54958 bytes, sha256 2539ab7026a6cc3d340e0105fb7a1040c61642e946aeabe338e82b491db82b22, 320 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3.5, openings 3.5, features 3, materials 4, footprint fit 3. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Separated abutting houses with 1.2m gap, steepened both gables to photo pitch (821 ridge 9.0, 819 ridge 7.6), pulled sheds/lean-tos inside merged footprint, whiter board siding.
Render3: render3. Model 54951 bytes, sha256 4940e91c1818ed0f468a13cf8834301d10c71641fe7a05576165c336b414bada, 320 tris, iterations=3, reviewer=independent-judge.
