---
nrhp_ref: '95001077'
name: Treu, John, House
state: arizona
county: cochise
city: Bisbee
address: 205 W. Vista, Warren Townsite
gers_id: 0002f583-b90a-474a-8662-c00c4636bfca
overture_version: 1
status: finished
held_reason: null
lon: -109.87988595
lat: 31.41285562
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001077
sculpt: sculpt.py
anchor:
  lon: -109.87988595
  lat: 31.41285562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000439bd2b04e785bc08a0453cdac693f409654127e4e785bc08c61f316b4693f409b1f7f6951785bc0806b8203b5693f4047663f9c51785bc0548f34b8ad693f40439bd2b04e785bc08a0453cdac693f40
  bbox:
  - -109.8799811
  - 31.412793
  - -109.8797908
  - 31.4129183
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001077 — Treu, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1919 John Treu House: 2-story brick/frame Arts & Crafts bungalow, modified rectangle 48ft deep x36ft wide +12ft south ell (48ft front), steep side-gable asphalt roof, brick 1st story, plaster/shingle 2nd, recessed front veranda 4 bays 5 massive brick piers, large shed dormer + balcony above veranda, rear shed dormer 8 windows, pergola porte cochere north brick piers, batten door diamond window (Section 7 + photo).

## Match decision

Chosen GERS `0002f583-b90a-474a-8662-c00c4636bfca` v1, score 90.0, dist 0.0 m,
area 210.0 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
point-in-footprint 210m2 score 90.0, fits documented plan+veranda. Identity: identity confident.
Anchor = footprint ring vertex-mean (-109.87988595, 31.41285562), never the NRHP point
([-109.87983066699996, 31.41281274200003]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.4×17.0 m block on footprint axes
   (u at 84.7°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.55, 0.32, 0.24, 1], roof [0.38, 0.34, 0.3, 1], accent [0.35, 0.26, 0.18, 1],
   texture brick.
5. Fix round (stage-5, = candidate): brick first storey vs pale plaster/shingle second-storey band split; front/rear shed dormers narrowed and set into roof with doors/windows on dormer walls, balcony slab/rail; veranda roof slab + rails between five brick piers (four bays); porte-cochere roof over piers; second-storey side windows. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 5.6 m / total 8.6 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 95001077 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: front shed dormer/balcony and rear dormer are crude slabs; brick first storey vs plaster/shingle second storey split is absent
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Point-in footprint is convincing and veranda piers, dormers, porte-cochere piers and two-storey openings are all attempted. Render massing is chaotic: dormer/balcony boxes overwhelm the steep side-gable roof, veranda is not clearly recessed in four bays, and material split does not read.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Openings regular in code but dormer masses over-complicate the silhouette; no signage issue.

## Re-judge (stage-5, independent)

Final scores: 3/3.5/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: front/rear shed dormers and balcony still read as protruding slabs against steep side-gable roof
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Brick first storey vs pale plaster/shingle second-storey split now visible; dormers narrowed/set into roof with openings on dormer walls, balcony slab/rail, veranda roof/rails between five brick piers (four bays), porte-cochere over piers and second-storey side windows added. Point-in footprint (score 90) fits documented plan; meets bar exactly despite dormer crudity.

Regression/detail check: vs stage-3: material split fixed, openings regular, dormer masses reduced though still dominant; no signage issue, no complexity beyond documented dormers/veranda/porte-cochere.
