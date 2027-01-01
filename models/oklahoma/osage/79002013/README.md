---
nrhp_ref: '79002013'
name: Hominy Osage Round House
state: oklahoma
county: osage
city: Hominy
address: Round House Sq. in Indian Village
gers_id: a7230d43-dee9-4c29-883d-6185e79fac86
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held merged-top rejected
lon: -96.38563948
lat: 36.41132582
eave_height_m: 3.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002013
sculpt: sculpt.py
anchor:
  lon: -96.38563948
  lat: 36.41132582
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004d56fb2aaf1858c0acb1df6ea43442402a583e26ad1858c053808351a4344240fba58f0aad1858c09e955929a93442401ea44c0faf1858c0f7c6b546a93442404d56fb2aaf1858c0acb1df6ea4344240
  bbox:
  - -96.3856914
  - 36.4112646
  - -96.3855616
  - 36.4114159
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held merged-top rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002013 — Hominy Osage Round House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1919 Hominy Osage Round House, 16-sided white frame building, conical shake-shingle roof with small conical vent/bell cap at peak opening, east front door + wide west door (pickup width), windows around, dirt floor/bleachers inside. Photo: low white polygonal walls, steep cone roof, small cap.

## Match decision

Chosen GERS `a7230d43-dee9-4c29-883d-6185e79fac86` v4, score 39.1, dist 0.9 m,
area 180.6 m², sources ['Microsoft ML Buildings']. REJECTED top 342.6m2 elongated merged footprint (14.2x27.9m bbox); chose idx1 score 39.1 dist 0.9m area 180.6m2 extents 16.4x11.0m, modelled 16-gon diameter 14m, identity_held.
Anchor = footprint ring vertex-mean (-96.38563948, 36.41132582), never the NRHP point
(-96.38555850699998, 36.41141980900005). Identity: identity_held merged-top rejected.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.0×14.0 m block on footprint axes
   (u at 87.9°, front at -v), roof form per evidence (round).
2. Openings/features: bay rhythm (0 front / 0 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.88, 0.86, 0.8, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.2, 0.2, 0.22, 1] texture clapboard.
Heights eave 3.2 m / total 7.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: merged-top rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002013 Hominy Osage Round House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: merged-top rejected
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1919 Hominy Osage Round House, 16-sided white frame building, conical shake-shingle roof with small conical vent/bell cap at peak opening, east front door + wide west door (pickup width), windows around, dirt floor/bleachers inside. Photo: low white polygonal walls, steep cone roof, small cap. Model: 1. Massing: footprint-rooted 14.0×14.0 m block on footprint axes (u at 87.9°, front at -v), roof form per evidence (round). 2. Openings/features: bay rhythm (0 front / 0 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculp Match: score 39.1, dist 0.9 m, area 180.6 m², sources ['Microsoft ML Buildings']. REJECTED top 342.6m2 elongated merged footprint (14.2x27.9m bbox); chose idx1 score 39.1 dist 0.9m area 180.6m2 extents 16.4x11.0m, modelled 16-gon diameter 14m, identity_held. Anchor = footprint ring vertex-mean (-96.3856394 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: merged-top rejected
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
