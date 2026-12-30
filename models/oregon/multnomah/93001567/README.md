---
nrhp_ref: '93001567'
nrhp_refs_all:
- '93001567'
name: Buyers Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 317 SW. Alder St.
gers_id: f5d109ed-7714-4de7-98a3-69b8c559b723
status: finished
publishable: true
held_reason: null
lon: -122.67541811999999
lat: 45.51912972
eave_height_m: 42.0
total_height_m: 45.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001567
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001567.py
model_file: models/oregon/multnomah/models-by-gers/f5d109ed-7714-4de7-98a3-69b8c559b723.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67541811999999
  lat: 45.51912972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000007fe012038ab5ec0cdb051d66fc246404f54dbf236ab5ec0d64c632074c2464016574bf03cab5ec0edb0d35977c24640ce00721d3eab5ec0e314c20f73c2464007fe012038ab5ec0cdb051d66fc24640
  bbox:
  - -122.6756662
  - 45.519038
  - -122.6752288
  - 45.5192673
  index_anchor_offset_m: 3.41
---

# 93001567 — Buyers Building

317 SW. Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f5d109ed-7714-4de7-98a3-69b8c559b723`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001567.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- /
- s
- u
- b
- s
- t
- i
- t
- u
- t
- e
- ;
-  
- c
- o
- m
- p
- l
- e
- x
- /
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
- i
- n
-  
- e
- v
- i
- d
- e
- n
- c
- e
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

Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001567 — Buyers Building, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 12st Buyers/Loyalty Building tripartite 2st cast-stone base 8st shaft 2st capital, belt courses cartouches, slender columns; photo east/south
Model: eave 42.0 m, total 45.0 m, floors 12, roof flat, front azimuth 180, GERS f5d109ed-7714-4de7-98a3-69b8c559b723, footprint area 477 m2, queue height 45.0, queue floors 12, score 78.4. Bespoke features: band(b,7.0,7.6,'trim',0.16); band(b,35.0,35.6,'trim',0.16); crests(b,FRONT,EAVE,7); awning_front(b,FRONT,4.2,0.92,1.6)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/93001567.py; models/oregon/by-gers/f5d109ed-7714-4de7-98a3-69b8c559b723/model.gltf + metadata.json; render1, render2, 93001567-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: tripartite shaft belt courses added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
