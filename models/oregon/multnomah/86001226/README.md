---
nrhp_ref: '86001226'
nrhp_refs_all:
- '86001226'
name: Zimmerman, Jacob, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 17111 NE Sandy Blvd.
gers_id: 9437f5ef-02c5-4a56-9195-7102501649e1
status: finished
publishable: true
held_reason: null
lon: -122.4871179111111
lat: 45.54861028888889
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001226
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
source_script: pipeline/manual/86001226.py
model_file: models/oregon/multnomah/models-by-gers/9437f5ef-02c5-4a56-9195-7102501649e1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.4871179111111
  lat: 45.54861028888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000000de9a6832b9f5ec0ba32a83638c64640d803f74d2b9f5ec04757e9ee3ac6464013d154f42c9f5ec00bf7802f3bc6464066e6b8092d9f5ec0ad7eb61f3ac646409bf342f02e9f5ec06b195f6a3ac64640008ba1412f9f5ec008a8154b36c646400de36e102d9f5ec0bb5285f535c64640547bc7df2c9f5ec05a58816b38c646400de9a6832b9f5ec0ba32a83638c64640
  bbox:
  - -122.4872593
  - 45.5485217
  - -122.4870181
  - 45.5486812
  index_anchor_offset_m: 1.95
---

# 86001226 — Zimmerman, Jacob, House

17111 NE Sandy Blvd., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `9437f5ef-02c5-4a56-9195-7102501649e1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001226.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**86001226 — Zimmerman, Jacob, House, Gresham**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Classic Revival/Eastlake farmhouse L-plan, 1st east kitchen wing, gable ends south(front)+west, expanded front porch turned posts/scroll brackets, slanted south bay, cedar-shingle gable, 1/1 sash, bargeboards; photos south front c1905+1985, east wing, west gable
Model: eave 6.8 m, total 9.8 m, floors 2, roof gable-front, front azimuth 180, GERS 9437f5ef-02c5-4a56-9195-7102501649e1, footprint area 213 m2, queue height 11.4, queue floors None, score 78.0. Bespoke features: porch_front(b,FRONT,0.92,2.2,3.2,5); balconies_front(b,FRONT,2,EAVE,count=1); bay_front(b,FRONT,2,EAVE,side=0.72,size=2.8); pediment_front(b,FRONT,EAVE,TOTAL-0.3,width_frac=0.62,depth=0.45)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: front gable + Eastlake porch too small; widened/deepened porch, enlarged front gable, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/86001226.py; models/oregon/by-gers/9437f5ef-02c5-4a56-9195-7102501649e1/model.gltf + metadata.json; render1, render2, 86001226-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/86001226-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/86001226-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Section 7/photo show a two-tier Eastlake porch with upper balustrade; render2 had only the ground porch. Added the upper porch tier across the south front.

Regenerated from bespoke `pipeline/manual/86001226.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
