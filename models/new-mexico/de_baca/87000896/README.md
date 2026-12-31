---
nrhp_ref: '87000896'
name: De Baca County Courthouse
state: new-mexico
county: de_baca
city: Fort Sumner
address: 500 blk. Ave. C
gers_id: fb2fa8bc-81f9-4fe5-8116-e6c20fbe85e2
overture_version: 2
status: finished
held_reason: null
footprint_problem: none
lon: -104.24346105
lat: 34.47220155
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000896
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.24346105
  lat: 34.47220155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000734c71b0920f5ac0c5292966733c4140e223bd03970f5ac0fbe0c677733c41405380de0a970f5ac015353dcd6e3c4140e5a892b7920f5ac0df7d9fbb6e3c4140734c71b0920f5ac0c5292966733c4140
  bbox:
  - -104.2435939
  - 34.4721293
  - -104.2433282
  - 34.4722738
publishable: true
---

# 87000896 — De Baca County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Spanish Colonial Revival 2.5-story blond brick/concrete courthouse, truncated hipped mixed clay-tile roof, NW chimney, projecting brick quoins, concrete floor band, 2/2 windows with lug sills, raised classically detailed portico with cast-concrete columns, balcony with iron railing above entablature, double doors/sidelights/transom, arched multi-light east entry detail. Text only: Photos PDF is the 22,151-byte not-digitized placeholder.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `fb2fa8bc-81f9-4fe5-8116-e6c20fbe85e2` v2, score 114.0,
dist 0.0 m, area 383.9 m², Overture name
'DeBaca County Court House', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.96 'DeBaca County Court House'"]. Score 114 point-in-footprint, name-sim 0.96; 24.4x16.0m rectangle. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-104.24346105, 34.47220155), never the
NRHP point (-104.24348133299998, 34.47218871700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   0°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 8.6 m / total 11.4 m from nomination form,
photo proportion and Overture height 7.309955596923828. Footprint problem:
none; photos not digitized. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Portico enlarged to 8m-wide raised deck on three cast columns with entablature, balcony deck and railing on three sides; corner quoins; larger arched east entry; dark 2/2 sash (accent was pale cream).
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Judge reviews

# Judge — 87000896 De Baca County Courthouse (de_baca)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87000896-render2.jpg, sheet
87000896-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4.0/3.0/2.5/3.5/4.5 = 3.5
Verdict: HELD
Largest discrepancy: Raised portico is a flat slab on thin posts; balcony/iron railing and classical detail do not read
footprintProblem: none

## Critique

Text-only (photos not digitized). Truncated hipped clay-tile roof, NW chimney, floor band, blond-brick texture and exact-name footprint are strong. Openings are regular but pale blank rectangles rather than 2/2 sash with lug sills; brick quoins and arched east entry detail are missing. No window-regularity regression; silhouette passes except portico/balcony.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87000896-s5a.jpg, 87000896-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87000896-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 4.0/3.5/3.5/3.5/4.5 = 3.8
Verdict: PASS
Largest discrepancy: Balcony iron railing and classical portico detail are thin/token at render scale
footprintProblem: none

### Re-judge critique

Text-only (photos not digitized). Truncated hipped clay-tile roof, NW chimney, floor band, blond-brick texture, quoins and exact footprint are strong; dark regular 2/2 sash and the raised portico with entablature/balcony now read, fixing the stage-3 flat slab. Regression: none; arched east entry present, though lug sills/capital ornament remain simplified.
