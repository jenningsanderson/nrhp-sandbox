---
nrhp_ref: '83000184'
name: Hillcrest
state: georgia
county: bleckley
city: Cochran
address: 706 Beech St.
gers_id: d6cafdba-5f84-44af-92ca-0e310f30d0cd
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest footprint, score 18.9
lon: -83.35120082
lat: 32.39407802
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000184
sculpt: sculpt.py
anchor:
  lon: -83.35120082
  lat: 32.39407802
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000441bdbc67ad654c06e1ee27a6f324040f7c2ae377bd654c09eea35e26e32404027c0b0fc79d654c02d211ff46c3240400a7f2b7e78d654c0c17861c66f32404057bdb2c178d654c0d23f77387032404057d7570d78d654c00795b88e713240408c43a27579d654c0cbb84ec873324040c25664cf79d654c08f447930733240405c46a0b07ad654c0062d24607432404091cc8f647bd654c06697b90a73324040441bdbc67ad654c0195cce007232404079a1ca7a7bd654c0bb59cd8470324040441bdbc67ad654c06e1ee27a6f324040
  bbox:
  - -83.3512866
  - 32.39395
  - -83.3510774
  - 32.3941765
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest footprint, score 18.9
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000184 — Hillcrest

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Hillcrest: two-story Neoclassical weatherboard house, hipped roof, brick foundation, four tall corbelled chimneys, massive two-story Ionic entrance portico with decorated pediment, one-story wrap-around porch with balcony in portico area, bracketed entablature, 1/1 sash (some leaded upper), double doors with sidelights/leaded overlights, rear kitchen ell. Photo 1 viewed.

## Match decision

Nearest 21.1m score18.9 area276.1 height8.16 fits two-story+hip; next candidates 37.9m height2.57 rejected as too low/small. Assumptive nearest<=25m on Beech St, identity_held. Chosen GERS `d6cafdba-5f84-44af-92ca-0e310f30d0cd` v4, score 18.9,
dist 21.1 m, area 276.1 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-83.35120082, 32.39407802), never the NRHP point
(-83.35151086799993, 32.39404611500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-8.5, 8.5, -8, 8) (u0,u1,v0,v1) on footprint axes
   (u at 48.0°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): projecting massive two-story Ionic portico (four tall columns on plinths with capitals, entablature, front-plane decorated pediment with disc, balcony rail) clear of the wrap-around porch on its own columns; chimneys embedded in the hip and taller.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 7.2 m / total 10.6 m from nomination form and
photo proportion. Palette wall [0.88, 0.86, 0.8, 1] roof [0.3, 0.3, 0.32, 1] accent [0.2, 0.24, 0.28, 1],
texture weatherboard. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/bleckley/83000184

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: massive two-story Ionic entrance portico with decorated pediment, wrap-around porch and balcony are absent/misplaced (pediment-like slab sits behind the roof) versus photo 1 / Section 7
footprintProblem: unsure-match

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7 + photo 1 viewed. Two-story hipped-roof weatherboard mass and chimneys approximate Hillcrest, but openings are sparse with an irregular small central window instead of regular 1/1 sash, double doors with sidelights/leaded overlights not readable, bracketed entablature weak, rear kitchen ell is a blank slab. White weatherboard/dark roof palette plausible. Match is assumptive nearest 21.1 m, score 18.9, identity_held, so footprint identity remains unsure despite area/height fit. Regression/detail: irregular window sizes/heights; four tall corbelled chimneys not all convincingly placed.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: front two-story Ionic portico/pediment is visible only behind/above the roof in this render, while the visible rear is sparse-windowed with a blank kitchen-ell slab; match identity remains assumptive
footprintProblem: unsure-match

Section 7 + photo 1: two-story hipped weatherboard mass, chimneys now embedded, wrap porch and tall portico pediment/columns improved over stage 3. Openings still sparse/irregular versus regular 1/1 sash and double doors with sidelights/leaded overlights not readable. White weatherboard/dark roof plausible. Regression/detail: irregular window sizes/heights remain; identity_held assumptive nearest caps footprint fit.
