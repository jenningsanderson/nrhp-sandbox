---
nrhp_ref: '04001155'
name: Navajo Nation Council Chamber
state: arizona
county: apache
city: Window Rock
address: W008-013 Circle Boulevard
gers_id: af6e2060-ad6f-455e-a284-1b7b76c407ee
overture_version: 2
status: finished
held_reason: null
lon: -109.05076267
lat: 35.68004085
eave_height_m: 5.5
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001155
sculpt: sculpt.py
anchor:
  lon: -109.05076267
  lat: 35.68004085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000740b5d8940435bc06fb2b2220fd74140141a2dac40435bc04b8ee0eb10d741406dfd99e642435bc02e39ee940ed741405545025743435bc0e36597b90ad7414079c5f8d541435bc026d75e5507d74140914f7e4141435bc04f50d4e308d741402dd2c43b40435bc0c039c89008d74140cdb2823a40435bc079e9263108d741406e96dc723f435bc03728ab3308d7414021cb82893f435bc03de5e2b908d7414099011d9c3e435bc02bea82b009d741401ccccb063e435bc0cbe149c109d74140fe56fcf03d435bc0d75bb9cd0ad7414040016fdc3d435bc0d69d38ca0bd74140d41c6a253e435bc05f8143030cd741403958a42e3e435bc06be745370cd74140da7d7d633e435bc0dc2c5e2c0cd74140631c6d663e435bc0b2c11d030dd7414015f252fb3e435bc0abe408be0ed74140eccec9413f435bc03a71dea40ed74140b6e67dd23f435bc0fe3e88090fd74140740b5d8940435bc06fb2b2220fd74140
  bbox:
  - -109.0509851
  - 35.6799113
  - -109.0506507
  - 35.6802039
publishable: true
footprint_problem: complex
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
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001155 — Navajo Nation Council Chamber

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

1935 Navajo Nation Council Chamber: flat-roofed octagonal Dakota-sandstone structure 70 ft diameter, 30 ft high, monumental hogan form, two tiers on radiating ponderosa vigas, battered rectangular piers projecting from eight corners rising 10+ ft above parapet, half-story octagonal clerestory recessed ~14 ft rising ~10 ft, east-facing main entrance with hand-adzed lintel, windowless north wall, two main-floor windows flanking entrance walls, eight clerestory window groups, canales. Aerial photo viewed.

## Match decision

Chosen GERS `af6e2060-ad6f-455e-a284-1b7b76c407ee` v2, score 115.0, dist 0.0 m,
area 590.6 m², sources OpenStreetMap. score 115.0 point-in-footprint, dist 0.0 m, area 590.6 m2, exact name, margin 115; footprint bbox includes corner piers/steps, octagon built to documented 70 ft. Identity certain.
Anchor = footprint ring vertex-mean (-109.05076267, 35.68004085), never the NRHP point
(-109.05083651599995, 35.680043270000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.3×21.3 m block on footprint axes (u at 0°,
   centre offset -5.0,1.9 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.40): radiating ponderosa vigas added projecting through all eight corner piers in two tiers (lower at parapet, upper at clerestory), canales retained at wall midpoints, wall reddened to red Dakota sandstone. Awaiting re-judge.

Heights eave 5.5 m / total 9.1 m from nomination form, documented
dimensions and photo proportion. Wall [0.62, 0.42, 0.32, 1], roof [0.55, 0.44, 0.36, 1], accent [0.32, 0.22, 0.16, 1],
texture ashlar. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 04001155 Navajo Nation Council Chamber

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Radiating ponderosa vigas projecting through the corner piers are absent (only small wall-midpoint boxes), though they are the building's most distinctive feature
footprintProblem: complex

Octagonal 70 ft mass, recessed clerestory, eight corner piers rising above the parapet, east entrance, windowless north clerestory side and flanking windows match the nomination and photos. Sandstone reads too pale/tan versus red Dakota sandstone. Footprint (590 m2, ~30 m bbox) exceeds the octagon, apparently including piers/steps/terrace, so fit is only adequate. No statue/spire-type silhouette error; piers are correctly massive.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Corner piers read as capped chimneys and lower roof planes are brown slabs; clerestory/octagon proportions remain simplified
footprintProblem: complex

Stage-5 adds the missing signature feature: radiating ponderosa vigas projecting through all eight corner piers in two tiers, with canales, octagonal massing, recessed clerestory, east entrance and reddened Dakota sandstone per nomination. Regression/detail: vigas are regular and evidenced, no statue/spire/signage confusion, no unsupported dormers; footprint bbox includes piers/steps so fit is complex but identity certain (exact name, point-in-footprint).
