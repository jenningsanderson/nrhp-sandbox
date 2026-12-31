---
nrhp_ref: '100002874'
name: Rock Island Passenger Station
state: oklahoma
county: caddo
city: Anadarko
address: 301 E Main St.
gers_id: cc2ce289-ce84-4429-8a2b-a9a3c968a420
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.23967134
lat: 35.07694491
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002874
sculpt: sculpt.py
anchor:
  lon: -98.23967134
  lat: 35.07694491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a0ed878e538f58c059ee1692dd8941407ee4d6a45b8f58c02ba4fca4da894140377d2c335b8f58c07448c55ad7894140fde31824588f58c0627b7775d88941400fc5d3e1578f58c0b0f0e489d6894140347cb031548f58c050864fdfd7894140e1d97976548f58c037c87fdcd98941404d65f61e538f58c0438aa658da894140a0ed878e538f58c059ee1692dd894140
  bbox:
  - -98.2399685
  - 35.0768597
  - -98.2394483
  - 35.0770743
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002874 — Rock Island Passenger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1911 Mission Revival Rock Island passenger station: one-story long low volume, Spanish pantile full-hip roof with wide flared overhanging eaves and exposed rafter tails, red brick lower walls to water table with dark beige stucco above, central projecting agent bay north and south with stepped angular Mission parapet, small cross-gable, concrete shield, tall 6/1 and 4/1 windows and half-light panel doors with transoms along both long elevations, ANADARKO eave signs at ends, brick chimney. Photos in nomination Text PDF viewed (Photos PDF not digitized, 2KB); aerial + south/east elevations.

## Match decision

Chosen GERS `cc2ce289-ce84-4429-8a2b-a9a3c968a420` v4, score 90.0, dist 0.0 m,
area 661.3 m², sources Microsoft ML Buildings, margin 90.0.
score 90.0 point-in-footprint; outline 46.4m long matches 146ft passenger volume, depth oversize (platform/roof merged); breezeway+express room west of outline excluded and flagged.
Anchor = footprint ring vertex-mean (-98.23967134, 35.07694491), never the NRHP point
(-98.23970199999997, 35.076981000000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 10.3°,
   u -25.0..20.0 m, v -5.0..5.0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, awnings/porch/turret/signage as documented;
   lettering not modelled.

Heights eave 3.9 m / total 6.6 m from nomination description and
photo proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient (for 100002874, photos embedded in Text PDF; Photos PDF not digitized).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/3/3/3.5/2.5 = 3.00; Verdict: HELD.
Largest discrepancy: breezeway + express room (48ft of 194ft total) not modelled and footprint depth oversize; agent bay/Mission parapet and ANADARKO signs weak.
Fix: Breezeway (open columns + roof) and express room (hip roof, freight doors, windows, brick water-table band) modelled west at documented 24+24ft (placement inferred west of footprint, flagged); agent-bay Mission parapets/shield enlarged, ANADARKO sign panels enlarged at ends+south (lettering not modelled). Oversize footprint depth unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 100002874 Rock Island Passenger Station
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-3 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: breezeway + express room (48ft of 194ft total) not modelled and footprint depth oversize; agent bay/Mission parapet and ANADARKO signs weak.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): 146ft passenger volume, pantile hip with flared eaves, brick/stucco bands, tall windows/doors and chimney present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimney present; signs lettering absent, openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: breezeway/express placement inferred west, oversize depth unchanged; full 194 ft composition now modelled.
footprintProblem: complex
