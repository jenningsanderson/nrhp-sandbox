---
nrhp_ref: '100001871'
name: First Congregational Church
state: oklahoma
county: woods
city: Waynoka
address: 1887 Cecil St.
gers_id: a352b3fa-3050-4aa6-854a-44b5de467bf9
overture_version: 4
status: finished
held_reason: null
lon: -98.87791868
lat: 36.5857006
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001871.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001871.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001871
sculpt: sculpt.py
anchor:
  lon: -98.87791868
  lat: 36.5857006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dda051152eb858c0afffdf7dfa4a4240fe6ac48231b858c0928a1068fa4a42408d0ea37b31b858c0fe32ce95f74a424088f8e2e62fb858c0f82ddf9ff74a4240cab95ee42fb858c0642c89a2f64a42407765170c2eb858c088a647aef64a4240dda051152eb858c0afffdf7dfa4a4240
  bbox:
  - -98.8780219
  - 36.5856517
  - -98.8778105
  - 36.5857694
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 100001871 — First Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized, Text-embedded exterior/interior photos viewed. 1926 Mission/Late Gothic Revival white stucco church, fronts south to Cecil St, raised first floor over full basement, cross-gabled asphalt roof behind Mission-shaped parapets, square bell tower off-centre west rising above roof with Mission parapets and pointed louvered vents S/W, double panel door with pointed opalescent transom in tower, concrete stairs with stucco wing walls, auditorium east with symmetrical triple pointed-arch stained-glass window on south, 3 pointed windows east, round stained window north, classrooms west/north with pointed opalescent windows, basement 1/1 windows in concrete wells all sides.

## Match decision

Chosen GERS `a352b3fa-3050-4aa6-854a-44b5de467bf9` v4, score 90.0, dist 0.0 m,
area 211.6 m², sources Microsoft ML Buildings. score 90 point-in-footprint, area 212m2, margin 66.7; L outline (auditorium extends south-east, classrooms west) matches nomination plan.
Anchor = footprint ring vertex-mean (-98.87791868, 36.58570060), never the NRHP point
(-98.87791999999996, 36.58573000000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -9.0..9.5 m, v -2.0..7.5 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form and photo
proportion. Palette WALL [0.92, 0.9, 0.85, 1] / ROOF [0.38, 0.3, 0.26, 1] / ACCENT [0.25, 0.35, 0.45, 1],
texture stucco. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100001871 First Congregational Church
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Mission-shaped parapets, pointed louvered tower vents and basement windows are simplified; Photos PDF not digitized, exterior from Text-embedded photos
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): White stucco cross-gabled church with off-centre square bell tower, entry stairs, triple pointed-arch auditorium window and L plan matches Section 7; point-in footprint score 90 outline matches plan.
Regression/detail check: Pointed windows regular, tower correct (not spire), no spurious dormers/chimney; parapet silhouette simplified.
