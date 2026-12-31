---
nrhp_ref: '75000370'
name: Harquahala Peak Observatory
state: arizona
county: la_paz
city: Wenden
address: E of Wenden off U.S. 60
gers_id: 762440a9-5db1-4b02-a3d0-7d807e5a9ac2
overture_version: 1
status: held
held_reason: 'identity reassigned: exact-name sole candidate 248m from NRHP point'
lon: -113.34663855
lat: 33.81118858
eave_height_m: 6.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000370
sculpt: sculpt.py
anchor:
  lon: -113.34663855
  lat: 33.81118858
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095a938c42e565cc0d498b5b9d6e740401180c9d72f565cc039d4efc2d6e74040a03ab1e22f565cc0824aa654d3e74040246420cf2e565cc0884f954ad3e7404095a938c42e565cc0d498b5b9d6e74040
  bbox:
  - -113.3466727
  - 33.8111356
  - -113.3466044
  - 33.8112415
publishable: false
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
  held_reason: 'identity reassigned: exact-name sole candidate 248m from NRHP point'
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000370 — Harquahala Peak Observatory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

1920 Smithsonian solar observatory: two-story double-walled adobe building on rock-and-mortar foundation, sided and roofed with corrugated tin, basement/first-floor entrance at southern end with metal barred door, second-floor entrances east and west with wooden porches (west porch intact), lightning rods on roof, cement water catchment at north end, small corrugated storage shed to south (not modelled). Photo viewed: steep tin gable, sparse openings.

## Match decision

Chosen GERS `762440a9-5db1-4b02-a3d0-7d807e5a9ac2` v1, score 25.0, dist 248.4 m,
area 70.4 m², sources OpenStreetMap. exact-name candidate 'Harquahala Peak Observatory', score 25.0 (name-sim 1.00), dist 248.4 m from NRHP point (point evidently offset on peak), area 70.4 m2, sole candidate. Identity high by name/site isolation; identity_held for point offset.
Anchor = footprint ring vertex-mean (-113.34663855, 33.81118858), never the NRHP point
(-113.34622778299996, 33.81346491200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×6.1 m block on footprint axes (u at 88.8°,
   centre offset 0,0 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.40): silvery corrugated-tin walls/roof, plain texture (was tan clapboard), thinner paler rock foundation, east second-floor porch added beside west porch, symmetric invented windows reduced to sparse irregular openings. Awaiting re-judge.

Heights eave 6.2 m / total 7.9 m from nomination form, documented
dimensions and photo proportion. Wall [0.62, 0.6, 0.57, 1], roof [0.72, 0.71, 0.68, 1], accent [0.25, 0.24, 0.23, 1],
texture clapboard. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 75000370 Harquahala Peak Observatory

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Corrugated-tin siding is rendered as tan clapboard-textured walls, and only the west second-floor porch is modelled (east porch missing)
footprintProblem: none

Two-story steep tin gable on a rock foundation, southern basement door, east/west second-floor doors, lightning rods and north catchment are present and match Section 7/photos. Window pattern is symmetrically invented where photos show sparse irregular openings. Walls should read silvery corrugated metal like the roof, not tan; foundation band is too dark/thick. Exact-name footprint is convincing despite the offset NRHP point.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: East/west porch decks are oversized thin slabs on full-height thin posts, and walls read warm grey rather than silvery vertical corrugated tin
footprintProblem: none

Stage-5 fixes the stage-3 verdict items: silvery plain wall/roof palette, thinner paler foundation, documented east second-floor porch added beside west, and symmetric invented windows reduced to sparse irregular openings matching Section 7/photos (corrugated tin siding/roof, lightning rods, north catchment, southern basement door retained). Regression/detail: no new unsupported complexity; window regularity now appropriately irregular, rods present, no signage/chimney/dormer invented. Porch construction remains the main simplification.
