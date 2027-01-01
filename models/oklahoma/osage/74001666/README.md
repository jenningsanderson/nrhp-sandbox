---
nrhp_ref: '74001666'
name: Osage Agency
state: oklahoma
county: osage
city: Pawhuska
address: Agency Hill
gers_id: 0d6fb0b0-cb01-477e-99a1-cb77f19716ea
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held complex - superintendent
  house only
lon: -96.34058045
lat: 36.66584005
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001666.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001666.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001666
sculpt: sculpt.py
anchor:
  lon: -96.34058045
  lat: 36.66584005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000fa8ed15cc1558c029e219d93a5542407f880d16ce1558c0299a62693b5542409626005ace1558c0184f4efe38554240202ae851cc1558c0ef17586c38554240cd429660cc1558c0c0db72e437554240aab706b6ca1558c09cd77d6c375542409ef5df39ca1558c064e025dd3b5542409e375f36cb1558c0cf7c73243c5542401bcc704dcb1558c035a440553b5542407ad10d03cc1558c0ac4a6c883b5542400fa8ed15cc1558c029e219d93a554240
  bbox:
  - -96.3407197
  - 36.6657539
  - -96.3404679
  - 36.6658979
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held complex - superintendent
    house only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001666 — Osage Agency

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Osage Agency complex on Agency Hill; modelled building is the named footprint 'Osage Nation Superintendent's Home' immediately south of present Agency building: two-story sandstone, wrap-around open porch east/north with semi-enclosed sleeping porch above (later), roof line with widow's walk unchanged since 1870s. Other agency buildings (dormitory, 1922 agency) not modelled - complex flagged.

## Match decision

Chosen GERS `0d6fb0b0-cb01-477e-99a1-cb77f19716ea` v2, score 24.3, dist 15.7 m,
area 223.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 24.3 dist 15.7m area 223.3m2 name 'Osage Nation Superintendent's Home'; complex identity_held, modelled named building only.
Anchor = footprint ring vertex-mean (-96.34058045, 36.66584005), never the NRHP point
(-96.34029245999994, 36.665891755000075). Identity: identity_held complex - superintendent house only.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×20.5 m block on footprint axes
   (u at 80.0°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (5 front / 4 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 6.8 m / total 9.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: complex - superintendent house only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 74001666 Osage Agency
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: complex - superintendent house only
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Osage Agency complex on Agency Hill; modelled building is the named footprint 'Osage Nation Superintendent's Home' immediately south of present Agency building: two-story sandstone, wrap-around open porch east/north with semi-enclosed sleeping porch above (later), roof line with widow's walk unchanged since 1870s. Other agency buildings (dormitory, 1922 agency) not modelled - complex flagged. Model: 1. Massing: footprint-rooted 15.2×20.5 m block on footprint axes (u at 80.0°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (5 front / 4 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt. Match: score 24.3, dist 15.7 m, area 223.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 24.3 dist 15.7m area 223.3m2 name 'Osage Nation Superintendent's Home'; complex identity_held, modelled named building only. Anchor = footprint ring vertex-mean (-96.34058045, 36.66584005), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: complex - superintendent house only
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
