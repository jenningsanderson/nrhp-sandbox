---
nrhp_ref: '98000625'
nrhp_refs_all:
- '98000625'
name: Welch, Mathias, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 162 N. Second St.
gers_id: 33661161-32d2-4601-af3e-5724494b10ca
status: finished
publishable: true
held_reason: null
lon: -122.9175148
lat: 42.37638107142857
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000625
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
source_script: pipeline/manual/98000625.py
model_file: models/oregon/jackson/models-by-gers/33661161-32d2-4601-af3e-5724494b10ca.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.9175148
  lat: 42.37638107142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e21e4b1fbaba5ec024f48eae2d304540ef2e617eb8ba5ec0794611082a30454019106b3bb7ba5ec0a86851442b304540789f3e5db8ba5ec03c646fce2d3045401367a08db7ba5ec0833e479a2e304540a8c7b60cb8ba5ec09af0a6b62f304540e21e4b1fbaba5ec024f48eae2d304540
  bbox:
  - -122.91761
  - 42.3762827
  - -122.9174336
  - 42.3764561
  index_anchor_offset_m: 2.7
---

# 98000625 — Welch, Mathias, House

162 N. Second St., Central Point, Jackson County, Oregon.

Status **finished**. GERS `33661161-32d2-4601-af3e-5724494b10ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**98000625 — Welch, Mathias, House, Central Point**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st vernacular Italianate brick L-plan ~30x40ft, symmetrical side-gabled north front double-pitched shingle roof boxed cornice centred cross gable, 3 bays tall narrow windows blind round arches, 3-bay hip front porch, ell lean-to porches, frame east attachment; photos north front, ell, brick window detail
Model: eave 3.8 m, total 6.4 m, floors 1, roof gable-side, front azimuth 0, GERS 33661161-32d2-4601-af3e-5724494b10ca, footprint area 135 m2, queue height 6.324465751647949, queue floors None, score 77.8. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8); porch_front(b,FRONT,0.85,2.4,3.0,4)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: front porch too shallow; deepened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/98000625.py; models/oregon/by-gers/33661161-32d2-4601-af3e-5724494b10ca/model.gltf + metadata.json; render1, render2, 98000625-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/98000625-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/98000625-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: centred cross gable and boxed cornice under-read over the three-bay hip-roofed porch; deepened the cross-gable pediment and added the boxed-cornice band.

Regenerated from bespoke `pipeline/manual/98000625.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
