---
nrhp_ref: '07000004'
name: St. John's Episcopal Church
state: idaho
county: power
city: American Falls
address: 328 Roosevelt St.
gers_id: 4347df07-3831-4d1c-83de-1a56e3f86ede
overture_version: 4
status: finished
held_reason: null
lon: -112.852021
lat: 42.782295333
eave_height_m: 5.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000004
sculpt: sculpt.py
anchor:
  lon: -112.852021
  lat: 42.782295333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000624ed02687365cc0e109bdfe24644540d28db0a888365cc06aa510c82564454060e63bf889365cc03143e3892064454056d4601a86365cc0bb46cb811e6445403fac376a85365cc0486b0c3a21644540d87e32c687365cc036ccd07822644540624ed02687365cc0e109bdfe24644540
  bbox:
  - -112.852171
  - 42.782181
  - -112.851893
  - 42.782403
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 07000004 — St. John's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; merged nave+ells footprint, internal divisions inferred from nomination dims. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

22.5x50.5ft 1-story frame Late Gothic Revival church, clapboard to sill/shingle above, gabled asphalt roof exposed rafters, 10x12ft bell tower/steeple front north with hipped entry hood, louvered lancet belfry, battlement merlons, steep pyramidal steeple Celtic cross, double lancet stained-glass sides, round south window, west ell, 1962 east ell addition 30x40ft shallower gable. Historic photos in Text viewed.

## Match decision

Corrected rematch score36.4 dist3.6m area273.2m2 L-shaped footprint (nave/west block + east addition), margin large. Original candidates ~112m east rejected (matcher bug).
Chosen GERS `4347df07-3831-4d1c-83de-1a56e3f86ede` v4, corrected score 36.4, dist 3.6 m,
area 273.2 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-112.852021000, 42.782295333), never the NRHP point
(-112.85207206099994, 42.782182119000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.5×18.9 m frame at -20°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.5 m / total 13.0 m from nomination form, stories and
photo proportion (Overture height None). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
East ell lowered (eave 3.9 m/ridge 5.7 m) so 22.5x50.5 ft nave and tower dominate merged footprint; spire steepened (base 9.5 m to 13.7 m, cross to 14.6 m); paired louvered belfry lancets with slats; arched ell windows; shingle-above-sill vs clapboard split.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Judge reviews

# Judge review — 07000004 St. John's Episcopal Church

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/3 = 3.4
Verdict: HELD
Largest discrepancy: Merged nave+ells footprint (273.2 m2) with inferred internal divisions; east ell roof mass overwhelms the 22.5x50.5 ft nave
footprintProblem: merged

Rematch dist 3.6 m score 36.4. Tower/steeple with cross, merlons, entry hood, double lancets and round south window give strong identity vs historic photos; belfry reads open-posted not louvered lancet, spire squat vs steep pyramidal, ell windows rectangular. Clapboard/shingle split not modelled.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. Tower/steeple/cross/merlons and lowered east ell restore nave dominance; lancet/round/arched ell openings regular, no regression.
Final scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: Merged nave+ells footprint with inferred internal divisions; belfry still reads partly open-posted between cornice and steep spire despite louvered lancets/slats
footprintProblem: merged
