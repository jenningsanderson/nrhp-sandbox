---
nrhp_ref: '79003445'
name: Clifton Casa Grande Building
state: arizona
county: greenlee
city: Clifton
address: 8 Park Ave.
gers_id: 141c89e4-4da0-4fcb-8da6-4d07a22edd51
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: nearest rejected half documented plan,
  chosen footprint converges 45x55ft'
lon: -109.29874512
lat: 33.05733933
eave_height_m: 4.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003445
sculpt: sculpt.py
anchor:
  lon: -109.29874512
  lat: 33.05733933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c059efdc20535bc0982144e856874040aec387c81f535bc06a7b05b353874040ced1996a1c535bc0f1248ee156874040a9c76c7f1d535bc0b48aa3175a874040c059efdc20535bc0982144e856874040
  bbox:
  - -109.2988808
  - 33.0572418
  - -109.2986094
  - 33.0574369
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: nearest rejected half documented
    plan, chosen footprint converges 45x55ft'
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003445 — Clifton Casa Grande Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

1874 Sonoran rock-and-adobe building about 45x55 ft, white stucco, basically flat roof with centre crown sloping north/south to open eaves, east/west parapets finished in fired brick, two early chimneys in east wall, central west entrance with double four-panel doors + 2-light transom, symmetric west windows, two rear openings each north/south, rear adobe/brick additions under shed roof east. Photo viewed: long white south wall, sign, gabled addition.

## Match decision

Chosen GERS `141c89e4-4da0-4fcb-8da6-4d07a22edd51` v2, score 1.9, dist 38.1 m,
area 273.6 m², sources Microsoft ML Buildings. Chosen 2nd candidate score 1.9, dist 38.1 m, area 273.6 m2 (22.1x12.5 m): width matches documented 45 ft and length covers 55 ft main block + rear additions. Nearest candidate (score 12.0, dist 28.0 m, 113.3 m2, 12.3x9.2 m) explicitly rejected: half the documented 230 m2 plan. Identity_held: low score, size convergence only.
Anchor = footprint ring vertex-mean (-109.29874512, 33.05733933), never the NRHP point
(-109.29840763799996, 33.05703944000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×12.5 m block on footprint axes (u at 29.2°,
   centre offset -2.6,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.00): pitched gable replaced with documented basically flat roof -- centre crown at 5.0 m sloping north/south to open eaves at 4.35 m, brick east/west parapets at 5.2 m; unsupported extra north/south windows removed (two rear openings each side remain). Identity still held (dimension-convergence match). Awaiting re-judge.

Heights eave 4.3 m / total 5.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.9, 0.88, 0.83, 1], roof [0.55, 0.5, 0.45, 1], accent [0.45, 0.28, 0.2, 1],
texture stucco. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 79003445 Clifton Casa Grande Building

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Main roof is modelled as a pitched gable instead of the documented basically flat roof with a low centre crown sloping to open eaves
footprintProblem: none

White stucco Sonoran block, central west double door with symmetric windows, brick-finished east/west parapets, two east-wall chimneys and shed-roof rear additions match Section 7/photo, but the gable silhouette contradicts the flat crowned roof and the parapets. Extra north/south windows beyond the two rear openings each side are unsupported. Identity remains held (nearest rejected on size, chosen by dimension convergence); chosen footprint dimensions themselves fit main block plus additions.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity/footprint remains unverified (chosen 2nd candidate on dimension convergence, score 1.9), and west entrance/signage detail is weak
footprintProblem: none

Stage-5 correctly replaces pitched gable with documented basically flat centre-crown roof sloping north/south to open eaves, brick east/west parapets, white stucco, and removes unsupported extra north/south windows (two rear openings each side retained). Regression/detail: no added complexity; roof/parapet silhouette now matches Section 7, chimneys present, signage lettering not modelled. Below pass bar on openings/features and identity confidence.
