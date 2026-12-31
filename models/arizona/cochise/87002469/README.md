---
nrhp_ref: '87002469'
name: Silver Peak Lookout Complex
state: arizona
county: cochise
city: Portal
address: Coronado National Forest
gers_id: 9b9d5e31-d140-4acb-8261-141614fd341c
overture_version: 1
status: finished
held_reason: null
lon: -109.19947188
lat: 31.90577064
eave_height_m: 2.8
total_height_m: 4.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002469
sculpt: sculpt.py
anchor:
  lon: -109.19947188
  lat: 31.90577064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000066f50eb7c34c5bc09f605a2fe1e73f40bfc7aa52c44c5bc0e5c46867e2e73f4048d9c7afc44c5bc0f84f3750e0e73f40ef062c14c44c5bc0b2eb2818dfe73f4090b9d7eec34c5bc05e013beddfe73f4066f50eb7c34c5bc09f605a2fe1e73f40
  bbox:
  - -109.1995048
  - 31.9057479
  - -109.1994455
  - 31.9057984
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002469 — Silver Peak Lookout Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

Silver Peak Lookout cab (photo viewed, distant on peak; Text not digitized): small square cab, window band, low hip/pyramid roof; complex of 3, modelled matched cab only. Detail limited by distant photo, labelled.

## Match decision

Chosen GERS `9b9d5e31-d140-4acb-8261-141614fd341c` v1, score 51.4, dist 9.3 m,
area 16.7 m², sources OpenStreetMap, name Silver Peak Lookout.
score 51.4, named 'Silver Peak Lookout', 16.7m2 at 9.3m. Identity: identity confident; complex, cab only; photo distant.
Anchor = footprint ring vertex-mean (-109.19947188, 31.90577064), never the NRHP point
([-109.19939722599997, 31.90568970000004]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 4.1×4.1 m block on footprint axes
   (u at 149.6°, front at +v), roof form per evidence (hip).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.78, 0.74, 0.68, 1], roof [0.38, 0.34, 0.3, 1], accent [0.25, 0.22, 0.2, 1],
   texture wood.
5. Fix round (stage-5, = candidate): isolated windows replaced by continuous glazed lookout band on all four walls (front split around door) with regular mullions, sill/head trim; pyramid roof. Cab only, complex remainder omitted. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 2.8 m / total 4.2 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 87002469 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: continuous lookout window band is reduced to isolated square windows; complex modelled as cab only
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Small square cab with low hip/pyramid roof on the named footprint matches the distant photo in massing. The defining glazed band with mullions is not continuous in the render, and detail is necessarily limited by the distant evidence. Other complex elements omitted.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular but too few for a lookout cab; roof silhouette correct, no spire/statue issue.

## Re-judge (stage-5, independent)

Final scores: 3.5/4/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: complex modelled as cab only; distant photo limits detail verification
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Continuous glazed lookout band with regular mullions and sill/head trim on all four walls (front split at door) replaces isolated windows; square cab and pyramid/low-hip roof on named Silver Peak Lookout footprint match distant photo. Other complex elements omitted and flagged, but matched cab passes.

Regression/detail check: vs stage-3: window band regular, roof silhouette correct, no spire/statue or invented detail. No regression.
