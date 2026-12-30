---
nrhp_ref: '91000732'
nrhp_refs_all:
- '91000732'
name: Cochran, William, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 3713 East Side Hwy.
gers_id: 01ef1858-dbab-456a-8fe1-f565f2a90584
status: finished
publishable: true
held_reason: null
lon: -114.08402646666667
lat: 46.51297361111111
eave_height_m: 3.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000732.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000732.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000732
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
source_script: pipeline/manual/91000732.py
model_file: models/montana/ravalli/models-by-gers/01ef1858-dbab-456a-8fe1-f565f2a90584.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08402646666667
  lat: 46.51297361111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000005211024d5f855cc08b5242b0aa414740f247ac2061855cc03d87e8c6aa414740cee4f62661855cc03e4569caa9414740bc48579f61855cc0508248d0a9414740f804e4a661855cc05617a6a5a84147409972744b61855cc06e5974a1a8414740e66be05861855cc028e1f890a641474082c3b0685f855cc04c2da578a64147405211024d5f855cc08b5242b0aa414740
  bbox:
  - -114.0840852
  - 46.5128928
  - -114.0839417
  - 46.5130242
  index_anchor_offset_m: 2.2
---

# 91000732 — Cochran, William, House

3713 East Side Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `01ef1858-dbab-456a-8fe1-f565f2a90584`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000732.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1.5st side-gable parallel street, low wide shed dormer
- full-width engaged porch solid shingle balustrade square 6x6 posts brackets
- centre door flanked pairs 9-over-1, exterior brick chimney west

## Gaps

- N
- o
- r
- t
- h
-  
- a
- d
- d
- i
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
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000732 — Cochran, William, House, Stevensville**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: Middle of trio; modern 4051 Eastside Hwy inside footprint. Queue nearest f1031b59 REJECTED (Harrington 3709/4045). NRHP point 12.1m. Score 55, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS 01ef1858-dbab-456a-8fe1-f565f2a90584 verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): 1.5st side-gable parallel street, low wide shed dormer; full-width engaged porch solid shingle balustrade square 6x6 posts brackets; centre door flanked pairs 9-over-1, exterior brick chimney west.
Cache: .cache-nrhp-text/91000732.pdf, .cache-nrhp-photos/91000732.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: North addition simplified. Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/91000732.py; models/montana/ravalli/models-by-gers/01ef1858-dbab-456a-8fe1-f565f2a90584.gltf (86070 bytes, sha256 5ee29f7794b492e659c979c7cf55eb6a5ededd790831acd5c91ed0b5ebad1820, 538 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3.5, openings 3, features 3.5, materials 3.5, footprint fit 3.5. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Flat porch slab replaced with sloped engaged porch roof; shed dormer lowered with sloped roof so 4 windows clear it; steps moved to porch front; dark shingle gable ends.
Render3: render3. Model 84901 bytes, sha256 d606d78b3b70a7303a2c8d961869fa46676896147a011af5c4c29f748cc529cd, 530 tris, iterations=3, reviewer=independent-judge.
