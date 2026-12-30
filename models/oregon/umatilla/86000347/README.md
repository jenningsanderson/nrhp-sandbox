---
nrhp_ref: '86000347'
nrhp_refs_all:
- '86000347'
name: Johnson--Ellis House
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 326 S.E. Second St.
gers_id: 5e88509c-721e-4575-ac8f-9e4ec257d916
status: finished
publishable: true
held_reason: null
lon: -118.78445784
lat: 45.67191709
eave_height_m: 5.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000347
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
source_script: pipeline/manual/86000347.py
model_file: models/oregon/umatilla/models-by-gers/5e88509c-721e-4575-ac8f-9e4ec257d916.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78445784
  lat: 45.67191709
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000202fff7c36b25dc0b88f81e101d6464056d22fb635b25dc054461273ffd5464003081f4a34b25dc04d55905500d646403375b22f34b25dc02a7fad0100d6464087037c1233b25dc06b2684b300d64640cef7f82933b25dc0940156fd00d646408d50227832b25dc053ca106c01d6464045b52d6f33b25dc0f287557204d646402c0bcb4436b25dc0932930ae02d64640202fff7c36b25dc0b88f81e101d64640
  bbox:
  - -118.7845757
  - 45.6718582
  - -118.7843304
  - 45.6720107
  index_anchor_offset_m: 3.04
---

# 86000347 — Johnson--Ellis House

326 S.E. Second St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `5e88509c-721e-4575-ac8f-9e4ec257d916`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000347.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**86000347 — Johnson--Ellis House, Pendleton**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Queen Anne 35x56ft crossed gables 45deg L open NW octagonal cupola over recessed porch, west principal facade, greenish-gold two shades white trim reddish sashes, shingle gables, hip bays south/east, rear kitchen/bedroom wings, basalt foundation, slender corbelled chimney; photos west facade, upper west/north/south, east rear
Model: eave 5.6 m, total 9.6 m, floors 2, roof gable-front, front azimuth 270, GERS 5e88509c-721e-4575-ac8f-9e4ec257d916, footprint area 192 m2, queue height 6.132861614227295, queue floors None, score 77.5. Bespoke features: tower_corner(b,FRONT,side=1,size=3.6,h=8.2,roof_h=2.8,octagon=True); porch_front(b,FRONT,0.75,2.6,3.3,4); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.62,depth=0.8); band(b,0,0.7,'stone',0.12)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: cupola read as silo, porch small; slimmed/tallened octagonal cupola, widened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/86000347.py; models/oregon/by-gers/5e88509c-721e-4575-ac8f-9e4ec257d916/model.gltf + metadata.json; render1, render2, 86000347-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/86000347-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/86000347-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: octagonal cupola over the recessed NW porch rendered as a solid round tower to the ground; reduced its diameter/height so it reads as a cupola over the porch, crossed gables retained.

Regenerated from bespoke `pipeline/manual/86000347.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
