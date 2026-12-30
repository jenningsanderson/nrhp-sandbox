---
nrhp_ref: '83004166'
nrhp_refs_all:
- '83004166'
name: Curry, Nathaniel, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1458 Quail Lane
gers_id: 7320e3cd-70c1-4299-b26e-f6e4aac85744
status: held
publishable: false
held_reason: HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent
  masses, needs rematch/split
lon: -123.43193
lat: 43.2641291
eave_height_m: 6.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004166
quality:
  verdict: held
  held_reason: HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent
    masses, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Held — HELD footprint 1997m2/69x56m vs house+veranda+addition
    ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split | Verdict: Held after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/83004166.py
model_file: models/oregon/douglas/models-by-gers/7320e3cd-70c1-4299-b26e-f6e4aac85744.gltf
index: models/oregon/douglas/index.yaml
---

# 83004166 — Curry, Nathaniel, House

1458 Quail Lane, Roseburg, Douglas County, Oregon.

Status **held** — held: HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split. GERS `7320e3cd-70c1-4299-b26e-f6e4aac85744`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83004166.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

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

Review verdicts: Verdict: Held — HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split | Verdict: Held after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83004166 — Curry, Nathaniel, House, Roseburg**

Verdict: Held — HELD footprint 1997m2/69x56m vs house+veranda+addition ~570m2; polygon merges farmyard/adjacent masses, needs rematch/split
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Queen Anne main 60ft front x77.5ft longest +54x40ft 1st north addition, encircling veranda 10ft 3 sides turned posts, hip roof low gables all elevations, square corner bay pyramidal roof turret-like, channel siding shingle belt, 1/1 sash, tall brick chimney; photos front/side veranda, corner bay, addition
Model: eave 6.8 m, total 9.8 m, floors 2, roof hip, front azimuth 180, GERS 7320e3cd-70c1-4299-b26e-f6e4aac85744, footprint area 1997 m2, queue height 5.165261268615723, queue floors None, score 77.6. Bespoke features: porch_front(b,FRONT,0.97,3.2,3.4,8); tower_corner(b,FRONT,side=1,size=4.0,h=7.4,roof_h=2.6); dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo (held footprint): hip too flat over merged polygon, veranda shallow; steepened roof, deepened veranda, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/83004166.py; models/oregon/by-gers/7320e3cd-70c1-4299-b26e-f6e4aac85744/model.gltf + metadata.json; render1, render2, 83004166-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review.

Re-read Section 7 from `conflation/oregon/cache/83004166-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/83004166-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: HELD confirmed: 1,997m2/69x56m merged polygon vs main 60x30ft + veranda + 54x40ft addition in Section 7; render is a farmyard-scale slab unlike the photo. Low hip gables modelled as three; still held for rematch/split.

Regenerated from bespoke `pipeline/manual/83004166.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
