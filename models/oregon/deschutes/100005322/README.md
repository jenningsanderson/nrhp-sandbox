---
nrhp_ref: '100005322'
nrhp_refs_all:
- '100005322'
name: Sphier, D.H., Building
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 901 NW Bond St.
gers_id: 9b599051-57a2-4098-86c1-5ba7d7502545
status: held
publishable: false
held_reason: HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only
  part of building, needs rematch/split
lon: -121.3132309
lat: 44.0584348
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005322
quality:
  verdict: held
  held_reason: HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only
    part of building, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment-substitute
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Held — HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom
    building; polygon is only part of building, needs rematch/split | Verdict: Held after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/100005322.py
model_file: models/oregon/deschutes/models-by-gers/9b599051-57a2-4098-86c1-5ba7d7502545.gltf
index: models/oregon/deschutes/index.yaml
---

# 100005322 — Sphier, D.H., Building

901 NW Bond St., Bend, Deschutes County, Oregon.

Status **held** — held: HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only part of building, needs rematch/split. GERS `9b599051-57a2-4098-86c1-5ba7d7502545`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005322.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment-substitute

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

Review verdicts: Verdict: Held — HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only part of building, needs rematch/split | Verdict: Held after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005322 — Sphier, D.H., Building, Bend**

Verdict: Held — HELD footprint 126m2 fragment vs 7000sqft (650m2) six-storeroom building; polygon is only part of building, needs rematch/split
Source: Substitute/text-only (labelled): NPS nomination not digitized (placeholder PNG returned); substitute City of Bend https://bendoregon.gov/departments/community-development/planning-division/historic-preservation/historic-preservation-stories/ and Cascade Business News 2022-03-16; text-only, no nomination photo reviewed
Evidence: SUBSTITUTE (NPS Text/Photos not digitized - placeholder PNG): City of Bend historic preservation page + Cascade Business News: 1917 six-storeroom brick building, 7000sqft, crenelated parapet, terra-cotta inserts, corbelled band, single-column corner entry Wall/Minnesota, transom band, flat awnings, dark brown brick
Model: eave 4.6 m, total 5.4 m, floors 1, roof flat, front azimuth 315, GERS 9b599051-57a2-4098-86c1-5ba7d7502545, footprint area 126 m2, queue height None, queue floors None, score 77.8. Bespoke features: crenellate(b,FRONT,EAVE,count=12); band(b,3.9,4.25,'trim',0.16); awning_front(b,FRONT,3.2,0.92,1.6); columns_front(b,FRONT,1,3.4,depth=1.2,width_frac=0.1,r=0.3)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs substitute text: crenellation/awning under-read on fragment; denser crenellation, deeper awning (held unchanged). Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/100005322.py; models/oregon/by-gers/9b599051-57a2-4098-86c1-5ba7d7502545/model.gltf + metadata.json; render1, render2, 100005322-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review.

Substitute sources only (NPS nomination not digitized; City of Bend historic preservation page + Cascade Business News, as labelled in sculptor evidence); no nomination photo exists to view. Largest discrepancy / fix: HELD confirmed (substitute sources only, NPS nomination not digitized): 126m2 footprint fragment vs 7,000sqft six-storeroom building. Crenellation set to six storeroom bays and the oversize awning reduced; still held for rematch/split.

Regenerated from bespoke `pipeline/manual/100005322.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
