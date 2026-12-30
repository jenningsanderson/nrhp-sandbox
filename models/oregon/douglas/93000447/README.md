---
nrhp_ref: '93000447'
nrhp_refs_all:
- '93000447'
name: Roseburg, Oregon, National Guard Armory
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1034 SE. Oak St.
gers_id: 940d76b4-ceef-4c24-b8f2-556064310d79
status: finished
publishable: true
held_reason: null
lon: -123.3427452
lat: 43.208632879999996
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000447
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
source_script: pipeline/manual/93000447.py
model_file: models/oregon/douglas/models-by-gers/940d76b4-ceef-4c24-b8f2-556064310d79.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.3427452
  lat: 43.208632879999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001400000020819ab5efd55ec0179925a6b09a4540c1f1c693eed55ec0886eac7aaf9a45400976b28aedd55ec0812f3b7ab29a454003fbf900eed55ec087be60dcb29a45400591a053ebd55ec0fa04f5d2b99a4540464f8017ecd55ec0ac4d08c2ba9a4540f22213f0ebd55ec006ad7603bb9a4540fd0c141deed55ec04696ccb1bc9a45403ffca13eeed55ec011830a58bc9a4540266f8099efd55ec0f854a934bd9a4540b9f13856f3d55ec08ca9aa86b39a454031b5a50ef2d55ec0a57be761b29a45402bc7bf2af2d55ec00a2debfeb19a45406c5a2904f2d55ec09f628b93b19a45408a5ccbbff1d55ec0c3802557b19a4540f640d076f1d55ec034226294b19a4540bb59cd84f0d55ec01dfa38e4b09a4540f6fe507af0d55ec088821953b09a4540afaeaf1af0d55ec0c4e28112b09a454020819ab5efd55ec0179925a6b09a4540
  bbox:
  - -123.3429771
  - 43.2084802
  - -123.3424882
  - 43.2088991
  index_anchor_offset_m: 7.47
---

# 93000447 — Roseburg, Oregon, National Guard Armory

1034 SE. Oak St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `940d76b4-ceef-4c24-b8f2-556064310d79`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000447.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**93000447 — Roseburg, Oregon, National Guard Armory, Roseburg**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Tudor roughcast stucco RC armory: south 2st front 35x88.7ft, massive segmental-arch entry portal, castellated octagonal towers flanking + smaller corner towers, cast-stone belt/label trim, north drill hall bow-string/barrel roof buttresses segmental windows; photos south front, east, north drill hall
Model: eave 8.6 m, total 12.4 m, floors 2, roof barrel, front azimuth 215, GERS 940d76b4-ceef-4c24-b8f2-556064310d79, footprint area 997 m2, queue height None, queue floors None, score 77.8. Bespoke features: tower_corner(b,FRONT,side=-1,size=4.2,h=10.6,roof_h=0.7,octagon=True); tower_corner(b,FRONT,side=1,size=4.2,h=10.6,roof_h=0.7,octagon=True); crenellate(b,FRONT,EAVE,count=16); columns_front(b,FRONT,2,5.2,depth=1.8,width_frac=0.2,r=0.55); band(b,4.2,4.5,'trim',0.14)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: octagonal towers/entry portal too small vs barrel drill hall; enlarged towers + portal piers. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/93000447.py; models/oregon/by-gers/940d76b4-ceef-4c24-b8f2-556064310d79/model.gltf + metadata.json; render1, render2, 93000447-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/93000447-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/93000447-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: castellated octagonal entry towers were dwarfed by the barrel drill hall; enlarged/raised both towers to the parapet line and densified the castellated parapet.

Regenerated from bespoke `pipeline/manual/93000447.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
