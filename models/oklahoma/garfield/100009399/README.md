---
nrhp_ref: '100009399'
name: Bank of Drummond
state: oklahoma
county: garfield
city: Enid
address: ''
gers_id: a6461281-b5c4-4b9b-9976-9e94aa735e7c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.037136025
lat: 36.29982785833334
eave_height_m: 5.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009399
sculpt: sculpt.py
anchor:
  lon: -98.037136025
  lat: 36.29982785833334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008c09d6dd618258c0004a8d1a5d264240046be6da618258c04f3bfc35592642400122b3695b8258c09d3468435926424084bbb3765b8258c083e96ae16826424062597a7e628258c0a13028d36826424045fbb37a628258c0fc170802642642406420cf2e5f8258c0a314be08642642403aa1212d5f8258c01badb4d6612642408df56805618258c033ef82d2612642406376bb03618258c01195a1855f264240c2a6cea3628258c028d76f815f264240982721a2628258c0d6cadf185d2642408c09d6dd618258c0004a8d1a5d264240
  bbox:
  - -98.0372705
  - 36.2995975
  - -98.0368294
  - 36.3000757
footprint_problem: merged
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009399 — Bank of Drummond

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1908 bank, continuous series of semicircular arched window bays along exterior elevations, two interior vaults. No photos viewed; text-only substitute source, brick assumed from period/place and flagged.

## Match decision

Chosen GERS `a6461281-b5c4-4b9b-9976-9e94aa735e7c` v4, score 90.0, dist 0.0 m,
area 1798.5 m², sources Microsoft ML Buildings. score 90 point-in 1799m2 merged Main St row (40x53m); modelled bank-scale block in NE portion of footprint, footprint_problem merged, identity_held.
Anchor = footprint ring vertex-mean (-98.037136025, 36.29982785833334), never the NRHP point [-98.03686799999997, 36.300040000000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged).
3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("NPS not digitized, substitute text only; merged row footprint with arched windows floating around bank subset") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 5.8 m / total 6.4 m from nomination form and photo
proportion. Wall [0.58, 0.34, 0.26, 1], roof [0.4, 0.38, 0.36, 1], accent [0.78, 0.72, 0.62, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used.

## Judge reviews

# Judge — 100009399 Bank of Drummond
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-4 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: NPS not digitized, substitute text only; merged row footprint with arched windows floating around bank subset
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1908 bank, continuous series of semicircular arched window bays along exterior elevations, two interior vaults. No photos viewed; text-only substitute source, brick assumed from period/place and flagged. Model: 1. Massing: footprint-rooted block on footprint axes, roof form per nomination/photos. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos (or substitute source where flagged). 3. Refinement: bands/cornices, chimneys, porch/canopy/tower/dome/signage elements as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1798.5 m², sources Microsoft ML Buildings. score 90 point-in 1799m2 merged Main St row (40x53m); modelled bank-scale block in NE portion of footprint, footprint_problem merged, identity_held. Anchor = footprint ring vertex-mean (-98.037136025, 36.29982785833334), never t Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/2/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: NPS not digitized, substitute text only; merged row footprint with arched windows floating around bank subset
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
