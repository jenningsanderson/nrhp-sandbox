---
nrhp_ref: '97001602'
name: Pierce, N. Clyde, House
state: arizona
county: maricopa
city: Phoenix
address: 4505 E. Osborn Rd.
gers_id: 5cf4f0d0-7626-4096-857c-8eb6e758269f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9837147
lat: 33.4870838
eave_height_m: 6.4
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001602
sculpt: sculpt.py
anchor:
  lon: -111.9837147
  lat: 33.4870838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000094de37bef6fe5bc04930d5cc5abe40404c18cdcaf6fe5bc0e0490b9755be4040c4b0c398f4fe5bc03f52448655be4040dcf29194f4fe5bc0f180b22957be40408f6fef1af4fe5bc0f180b22957be4040bff38b12f4fe5bc0a96c585359be40409b030473f4fe5bc0a96c585359be4040b345d26ef4fe5bc05a9bc6f65abe4040ac3aab05f6fe5bc02b172aff5abe4040ac3aab05f6fe5bc078b471c45abe404094de37bef6fe5bc04930d5cc5abe4040
  bbox:
  - -111.983813
  - 33.486985
  - -111.983647
  - 33.487152
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001602 — Pierce, N. Clyde, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926-27 two-story stucco-over-frame Spanish Colonial Revival, elongated plan, one-story northern front extension (living/library/entry), asymmetrical north facade, projecting arched entry porch west-of-center with round-arched wood door, four sets of three round-arched Palladian windows (two per floor), low gable roof on two-story center and over living room, low shed roofs elsewhere, all red terra cotta tile, little eave overhang, east second-story wood balcony under shed roof on turned columns, west porte cochere on square masonry columns, two large stuccoed chimneys with bell-shaped caps flanking library/living room, louvered gable vents. Photos looking south viewed.

## Match decision

Chosen candidate score 34.0, dist 6.0m, area 248.5m2, height 5.14m; margin 5.4 over 100.6m2 southern rectangle (likely garage/outbuilding). Footprint 15.4x18.5m is deeper than photo frontage suggests (rear mass merged); documented ranges fitted inside footprint bbox, identity noted not held.
Chosen GERS `5cf4f0d0-7626-4096-857c-8eb6e758269f` v2, score 34.0, dist 6.0 m,
area 248.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.9837147, 33.4870838), never the NRHP point
(-111.98387568699997, 33.486975243000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   every range roofed (gable/hip/shed/flat-parapet as documented, valleys at junctions).
2. Openings/features: dense strip-panel openings (≤1.1 m wide) on modelled outer
   walls only, doors/porches/balcony/breezeway as documented; accent is dark glass only.
3. Refinement: parapets, vigas/trellis/pilasters, chimneys capped within total height,
   pale flat-roof insets; terracotta only where documented.

Heights eave 6.4 m / total 7.5 m. WALL [0.87, 0.8, 0.68, 1], ROOF [0.58, 0.3, 0.2, 1],
texture stucco; write_model stage=3 with texture/wall-color from stage 3.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 97001602 Pierce, N. Clyde, House

Independent judge (did not sculpt). Evidence: cache-az8-14 nomination Text Section 7 + Photos looking south, README/sculpt.py palette WALL [0.87,0.80,0.68] stucco / ROOF [0.58,0.30,0.20], candidate.gltf render. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: one-story front/rear mass is an oversized deep shed-roofed block (footprint 15.4x18.5 m, rear merged) that overwhelms the asymmetrical north facade; projecting arched entry porch and west porte cochere are not legible in render
footprintProblem: merged

## Critique
Two-story center with low tile roof, cream stucco, red terra-cotta roofs, arched Palladian triples, east balcony, and two large chimneys are present and palette is strong. However many side openings are oversized dark rectangular/X panels rather than round-arched Palladian rhythm, balcony porch reads as entry, porte-cochere columns are hidden, chimney bell-shaped caps are flat tokens, louvered gable vents not legible. Match score 34.0 at 6.0 m supports identity, but depth is elongated vs photo frontage.

## Regression / detail check
Palladian triples regular where placed; other windows overscaled. Silhouette chimneys correct in placement, caps wrong; no dormers/signage expected, balcony present.

## Re-judge (stage-5, separate re-judge)
Candidate hash verified equal to rounds/stage-5.gltf (md5 4f12231448598567ae155bda6453d4c9); no rebuild needed. Compared stage-5 render vs cache-az8-14 Section 7/photos (looking south) and vs stage-3.
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: merged/deep footprint (15.4x18.5 m) still makes the one-story/rear shed-roofed mass overwhelm the asymmetrical north facade; projecting arched entry porch and west porte cochere remain not legible in the render
footprintProblem: merged
Critique: Stage-5 shrinks/lowers the rear range and shallows the front shed, and arched Palladian triples, east balcony, cream stucco/red terra-cotta palette, and two large chimneys with stepped bell-like caps are present. Side/rear openings remain oversized dark X panels rather than round-arched rhythm, balcony reads more clearly than the entry porch, porte-cochere columns are hidden/absent in view, and louvered gable vents are not legible. Match score 34.0 at 6.0 m supports identity, but depth remains elongated vs photo frontage.
Regression/detail: Improvement vs stage-3 without added unevidenced complexity — rear mass reduced, Palladian triples stay regular; silhouette chimneys/balcony correct in placement, caps improved but still token, no dormers/signage expected.
