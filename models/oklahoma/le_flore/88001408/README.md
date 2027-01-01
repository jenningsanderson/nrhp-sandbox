---
nrhp_ref: '88001408'
name: Williams School
state: oklahoma
county: le_flore
city: Cameron
address: NW of Cameron
gers_id: 7c12ae3e-2f0f-4e5f-871a-efc33485eea0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  (37.5m)
lon: -94.55048143
lat: 35.16681532
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001408
sculpt: sculpt.py
anchor:
  lon: -94.55048143
  lat: 35.16681532
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cabf3b9e3ba357c009f1924957954140ddd7dc2c39a357c0a4b5584057954140e3dccb2239a357c0d03582435e954140b89965aa3ba357c03571bc4c5e9541406ab702af3ba357c0f5bbb0355b954140119dafa33ba357c0f5bbb0355b954140d0db33a63ba357c061d4ff835995414076c1e09a3ba357c061d4ff8359954140cabf3b9e3ba357c009f1924957954140
  bbox:
  - -94.5505178
  - 35.1667252
  - -94.5503623
  - 35.1669403
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    (37.5m)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001408 — Williams School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1936-37 single-story rectangular 72x40ft untooled native sandstone, hipped composition-shingle roof, blind gable dormer above frontal entry archway, end entries recessed behind arches, window openings to eaves partly enclosed with wood inserts, two chimneys in photo.

## Match decision

Chosen GERS `7c12ae3e-2f0f-4e5f-871a-efc33485eea0` v4, score 2.5, dist 37.5 m,
area 327.4 m², sources ['Microsoft ML Buildings']. nearest candidate score 2.5 dist 37.5m area 327.4m2 extents 23.7x14.1m vs nomination 21.9x12.2m; no closer plausible footprint, size-convergence identity_held.
Anchor = footprint ring vertex-mean (-94.55048143, 35.16681532), never the NRHP point
(-94.54997865399997, 35.166605713000024). Identity: identity_held size-convergence (37.5m).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.7×14.1 m block on footprint axes
   (u at 89.5°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (0 front / 4 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 4.2 m / total 6.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): dormer/gable window centred on front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence (37.5m)") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001408 Williams School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence (37.5m)
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1936-37 single-story rectangular 72x40ft untooled native sandstone, hipped composition-shingle roof, blind gable dormer above frontal entry archway, end entries recessed behind arches, window openings to eaves partly enclosed with wood inserts, two chimneys in photo. Model: 1. Massing: footprint-rooted 23.7×14.1 m block on footprint axes (u at 89.5°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (0 front / 4 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt. Match: score 2.5, dist 37.5 m, area 327.4 m², sources ['Microsoft ML Buildings']. nearest candidate score 2.5 dist 37.5m area 327.4m2 extents 23.7x14.1m vs nomination 21.9x12.2m; no closer plausible footprint, size-convergence identity_held. Anchor = footprint ring vertex-mean (-94.55048143, 35.16681532),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence (37.5m)
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds dormer/gable window centred on front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
