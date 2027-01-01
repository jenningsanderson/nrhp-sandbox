---
nrhp_ref: '85000684'
name: Cooper, C. L., Building
state: oklahoma
county: mcintosh
city: Eufaula
address: 5B and Harrison
gers_id: 8ce44e90-3aaa-4721-be82-019a8c5df258
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.58000045
lat: 35.28438645
eave_height_m: 7.0
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000684
sculpt: sculpt.py
anchor:
  lon: -95.58000045
  lat: 35.28438645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f7ccd1720e557c0c53a55be67a44140ba579c2020e557c0c0df79f365a4414009b99c5c1de557c02bf290ce65a441406eddcd531de557c0304d6c9967a441401f7ccd1720e557c0c53a55be67a44140
  bbox:
  - -95.5800859
  - 35.2843569
  - -95.579915
  - 35.284416
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000684 — Cooper, C. L., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

C.L. Cooper Building: two-story detached 20x60 ft common-bond red-brick commercial, sloping roof stepped parapet two sides, one-bay west facade framed by two-story pilasters, pair panelled doors + pair 2/2 sash first floor (weatherboard infill), pair 3/2 metal windows second with segmental arches/bricked transoms, south side five second-floor 2/2 windows, rear door + bricked windows, toothed cornice; photos show narrow front, long blank-ish side.

## Match decision

Chosen GERS `8ce44e90-3aaa-4721-be82-019a8c5df258` v2, score 38.7, dist 1.3 m,
area 92.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 38.7 dist 1.3 m, footprint 6.0 m wide = 20 ft facade, 15.3 m deep vs 60 ft; frame swapped front short end.
Anchor = footprint ring vertex-mean (-95.58000045, 35.28438645), never the NRHP point
(-95.58005027099995, 35.284348728000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 6.0×15.3 m block (centre offset 0.0,-0.0 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.0 m / total 7.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): stepped parapet, toothed cornice, pilaster west front, south windows, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 85000684 Cooper, C. L., Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/3 = 2.4
Verdict: HELD
Largest discrepancy: depth 15.3m vs documented 60ft and south five second-floor windows, stepped parapet, toothed cornice and pilaster-framed west facade barely read; red brick pale
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Narrow 20ft facade/deep detached commercial block proportion is right, pair doors/windows coded, but segmental arches/transoms and side rhythm lost in render. Score 38.7 identity reasonable.
Regression/detail check: Windows regular where visible, no spurious dormers/chimney; parapet silhouette weak.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: depth 15.3m vs documented 60ft and south five second-floor windows, stepped parapet, toothed cornice and pilaster-framed west facade barely read; red brick pale
footprintProblem: too-small
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (stepped parapet, toothed cornice, pilaster west front, south windows, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
