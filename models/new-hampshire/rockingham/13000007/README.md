---
nrhp_ref: 13000007
name: North School
state: new-hampshire
county: rockingham
city: Kensington
address: 63 Amesbury Rd.
gers_id: e01f1554-a6fd-4a9b-945c-3af55590c6f6
overture_version: 1
status: finished
held_reason: null
lon: -70.949392557
lat: 42.939581157
eave_height_m: 4.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000007
sculpt: sculpt.py
anchor:
  lon: -70.949392557
  lat: 42.939581157
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008b4a8f4bc1bc51c02baf4b4343784540ead9626dc2bc51c036c75e94457845404f12013dc3bc51c00c3444ba44784540ba217cdec3bc51c01e0fc70446784540a7f809b1c4bc51c0cbfcfe2845784540a8b926eec2bc51c0af09698d41784540aff25f7bc1bc51c049c8f610437845408b4a8f4bc1bc51c02baf4b4343784540
  bbox:
  - -70.9495051
  - 42.9395005
  - -70.9492978
  - 42.9396368
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000007 — North School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF: 1842 Brick School, 1-story 4-bay gable-front brick, lower frame rear ell 1920, exterior brick rear chimney, granite steps, 4-light transom 6-panel door, 3x 12/12 facade windows, 5x 6/6 west wall, rear 12/12, gable 6/6 attic windows, corbelled brick cornice returns, plaque 'North School 1842' at cornice, south-facing set back from Moulton Ridge Rd.

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED tranche top candidates 222-280m from offset NPS point, unnamed/no convergence. Reassigned e01f1554 (tranche candidate 4) from state file: centroid 1m from nomination lat/lon 42.939576,-70.949395, area123 floors1 OSM, at NW corner Amesbury/Moulton Ridge per text. identity_held unnamed footprint.
Chosen GERS `e01f1554-a6fd-4a9b-945c-3af55590c6f6` v1, identity: assumptive identity_held: reassigned by nomination coordinates.
Anchor = footprint ring vertex-mean (-70.949392557, 42.939581157), never the NRHP point [-70.94890416199996, 42.94160430200003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis 35° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 4.3 m / total 6.9 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Stage 5 fix

5. Rear ell rebuilt as light frame (trim walls/gable, was same brick mass); plan re-rooted to the footprint outline (main 10x9.6 m + ell 4.9x5.4 m ~= 123 m2, was ~100 m2 underfill); dark brick with dark glass, plaque/base in trim, exterior rear brick chimney at ell rear, 5 west windows and rear 12/12 retained on the corrected plan. Identity still assumptive/unnamed, flagged.

## Judge reviews

# Judge review — 13000007 North School
Judge agent: separate judge (76c8ce00-9615-4cd3-a97c-5c9b19937a32)
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Rear frame ell modelled in same brick mass and plan underfills 123 m2 footprint; lighten ell, enlarge/check plan.
footprintProblem: unsure-match
1-story gable-front 4-bay form, 3 facade windows + offset door, attic window and 5 west windows match Section 7.
Lower rear ell, exterior rear chimney, granite steps and cornice plaque present.
Brick texture/colour in code but render reads beige and ell should be frame, not brick.
Identity assumptive/unnamed, though centroid ~1m from nomination coordinates at named corner; footprint fit only fair.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains assumptive/unnamed (centroid ~1 m from nomination coordinates) and the 'North School 1842' plaque is blank with corbelled cornice returns absent.
footprintProblem: unsure-match
Rear ell rebuilt as light frame, plan re-rooted to fill the 123 m2 footprint (main 10x9.6 m + ell 4.9x5.4 m), dark brick texture (mean ~108,50,38) with dark glass and trim plaque/base.
Facade 3 windows + door, attic window, 5 west windows and rear chimney retained in regular rhythm; no regression vs stage 3.
Improvement vs prior 3.40; footprint fit is fair given the unnamed but coordinate-convergent match.
