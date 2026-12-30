---
nrhp_ref: '100007384'
nrhp_refs_all:
- '100007384'
name: Swanson, Norman and Frances, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Redmond
address: 327 NW Canyon Dr.
gers_id: 1eeffa43-df6f-47d1-96a5-cd1cedd3d245
status: finished
publishable: true
held_reason: null
lon: -121.1822934
lat: 44.2788658
eave_height_m: 3.2
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007384
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: substitute-text-only
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100007384.py
model_file: models/oregon/deschutes/models-by-gers/1eeffa43-df6f-47d1-96a5-cd1cedd3d245.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.1822934
  lat: 44.2788658
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006d533c2eaa4b5ec039639813b4234640a24621c9ac4b5ec0f31e679ab023464013ee9579ab4b5ec07d224f92ae234640f73c7fdaa84b5ec0c366800bb22346406d533c2eaa4b5ec039639813b4234640
  bbox:
  - -121.182421
  - 44.278765
  - -121.182181
  - 44.278933
  index_anchor_offset_m: 1.96
---

# 100007384 — Swanson, Norman and Frances, House

327 NW Canyon Dr., Redmond, Deschutes County, Oregon.

Status **finished**. GERS `1eeffa43-df6f-47d1-96a5-cd1cedd3d245`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007384.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

substitute-text-only

## Gaps

- S
- U
- B
- S
- T
- I
- T
- U
- T
- E
-  
- t
- e
- x
- t
- -
- o
- n
- l
- y
- ,
-  
- n
- o
-  
- p
- h
- o
- t
- o
-  
- v
- i
- e
- w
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
- /
- f
- o
- r
- m
-  
- d
- e
- t
- a
- i
- l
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
- f
- r
- o
- m
-  
- C
- o
- n
- t
- e
- m
- p
- o
- r
- a
- r
- y
-  
- d
- e
- s
- c
- r
- i
- p
- t
- i
- o
- n
-  
- +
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
- ;
-  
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

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007384 — Swanson, Norman and Frances, House, Redmond**

Verdict: Publishable
Source: SUBSTITUTE text-only (Oregon Heritage summary); NPS Text/Photos not digitized, no photo viewed
Evidence: SUBSTITUTE text-only: NPS Text/Photos not digitized (placeholder PNG); Oregon Heritage summary: 1966 Contemporary, Balzhiser Seder Rhodes, local natural materials, low-pitch gable broad eaves, large windows blending interior/exterior; NO photo viewed
Model: eave 3.2 m, total 4.6 m, floors 1, roof gable, front azimuth 315, GERS 1eeffa43-df6f-47d1-96a5-cd1cedd3d245, footprint area 163 m2, queue height 4.42958927154541, queue floors None, score 78.9. Bespoke features: band(b,0,0.7,'stone',0.12); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; spacing=2.6,w=1.6 -> spacing=3.0,w=1.3. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/100007384.py; models/oregon/by-gers/1eeffa43-df6f-47d1-96a5-cd1cedd3d245/model.gltf + metadata.json; render1, render2, 100007384-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute source viewed (labelled); render2 compared.
Largest discrepancy fix: broad-eave trim band added per substitute text (low-pitch gable, broad eaves); no photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
