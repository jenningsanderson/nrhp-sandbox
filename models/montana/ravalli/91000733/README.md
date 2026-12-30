---
nrhp_ref: '91000733'
nrhp_refs_all:
- '91000733'
name: Cook, Wilbur, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 3717 East Side Hwy.
gers_id: 8f83a4ff-0692-4d7e-a812-2674c50b4f5b
status: finished
publishable: true
held_reason: null
lon: -114.08361847692308
lat: 46.51296925384615
eave_height_m: 3.35
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000733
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
source_script: pipeline/manual/91000733.py
model_file: models/montana/ravalli/models-by-gers/8f83a4ff-0692-4d7e-a812-2674c50b4f5b.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08361847692308
  lat: 46.51296925384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d0000001a283adc58855cc02b8c88bdab4147404f4ccdd45a855cc0e4c51dcaab414740962941da5a855cc0df985423aa414740d1e231a85b855cc05c165d28aa414740963daeb25b855cc01c615111a7414740e339b6f95a855cc09fe3480ca7414740d718cffb5a855cc05d3c725aa64147405bb8077c59855cc0f8003851a64147409d79837959855cc039a80e03a7414740fcb26ac658855cc0bc2a06fea64147403858eebb58855cc01a55e12aaa41474097a542e158855cc0af14b82baa4147401a283adc58855cc02b8c88bdab414740
  bbox:
  - -114.0837218
  - 46.5128881
  - -114.0835409
  - 46.5130551
  index_anchor_offset_m: 0.58
---

# 91000733 — Cook, Wilbur, House

3717 East Side Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `8f83a4ff-0692-4d7e-a812-2674c50b4f5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000733.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1.5st side-gable, shingle to sill/clapboard upper contrasting bands
- large front-gable shingle porch centre 6x6 posts, 21-pane door flanked 9/1, 15/1 sides
- east concrete block chimney, north enclosed porch addition

## Gaps

- B
- a
- r
- n
- /
- g
- a
- r
- a
- g
- e
-  
- o
- u
- t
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
- m
- o
- d
- e
- l
- e
- d
-  
- (
- c
- o
- m
- p
- l
- e
- x
- =
- m
- a
- t
- c
- h
- e
- d
-  
- b
- u
- i
- l
- d
- i
- n
- g
- )
- .

## Judge / review summary

Review verdicts: Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000733 — Cook, Wilbur, House, Stevensville**

Verdict: finished/publishable (sculptor render-vs-photo, iterations=2; independent judge pending coordinator)
Match: Eastmost of trio; modern 4057 Eastside Hwy inside footprint. Queue nearest 01ef1858 REJECTED (Cochran). NRHP point 18.0m. Score 55, assumptive=False. Overture release 2026-12-16.0 via stac.overturemaps.org, envelope+1km [-114.1746,46.23,-114.0709,46.5218], GERS 8f83a4ff-0692-4d7e-a812-2674c50b4f5b verified in fetched extract (16858 buildings).
Evidence (Section 7/inventory read, Photos viewed): 1.5st side-gable, shingle to sill/clapboard upper contrasting bands; large front-gable shingle porch centre 6x6 posts, 21-pane door flanked 9/1, 15/1 sides; east concrete block chimney, north enclosed porch addition.
Cache: .cache-nrhp-text/91000733.pdf, .cache-nrhp-photos/91000733.pdf (sequential fetch, no 429).
Render1 vs photo: massing/roof/porch/features checked at photo viewpoint; largest discrepancies fixed in iteration 2 (see script edit: proportions/porch/dormer/chimney adjustments per building).
Render2: render2 (render1 also saved).
Gaps: Barn/garage outbuildings not modeled (complex=matched building). Unseen elevations inferred plain; paint colours inferred where B&W.
Files: pipeline/manual/91000733.py; models/montana/ravalli/models-by-gers/8f83a4ff-0692-4d7e-a812-2674c50b4f5b.gltf (60901 bytes, sha256 6f2daf23c9f56a4698397fb843aee56b8f230bbc876073a6dfb12a88756219dd, 364 tris).

### Independent judge (2026-12-28, did not sculpt)
Scores /5: massing/roof 3, openings 3, features 3, materials 3.5, footprint fit 3.5. Verdict: finished (footprint >=2.5, no demotion).
Largest-discrepancy fix: Main ridge lowered 6.15->5.5 and centre porch gable narrowed/lowered (4.9->4.35) to photo pitch; steps moved to porch front; E chimney lowered.
Render3: render3. Model 60887 bytes, sha256 bcf92cabcdf865671d426a1bb2e5b783a01d73b48567d0cdba504fe1d988e788, 364 tris, iterations=3, reviewer=independent-judge.
