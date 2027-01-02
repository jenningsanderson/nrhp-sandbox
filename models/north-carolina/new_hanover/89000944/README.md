---
nrhp_ref: '89000944'
name: Walker, James, Nursing School Quarters
state: north-carolina
county: new_hanover
city: Wilmington
address: 1020 Rankin St.
gers_id: b2c44ba9-72ce-4645-beca-073495804ab6
overture_version: 2
status: finished
held_reason: null
lon: -77.93612685
lat: 34.241149050000004
eave_height_m: 15.0
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000944
  substitute_source: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/89000944.pdf
sculpt: sculpt.py
anchor:
  lon: -77.93612685
  lat: 34.241149050000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d66e6017ea7b53c019ccbadae51e4140640fa3d6ea7b53c0ce099057d61e41405365cee9e87b53c00a6af816d61e4140c5c48b2ae87b53c0552c239ae51e4140d66e6017ea7b53c019ccbadae51e4140
  bbox:
  - -77.9362084
  - 34.2409085
  - -77.9360453
  - 34.2413896
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: cbe3c195-d8e2-49ac-89f8-336634efa8ba F4
  rejudge_agent: 5f984d42-1e68-470d-830c-0070d81bf465 RJ4 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000944 — Walker, James, Nursing School Quarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. NARA nomination extract: 1921 four-story brick dormitory on raised basement, facade 19 bays, solarium section at north end, later south addition and centred rear (east) addition, original 6/6 sash, concrete foundation, asphalt roof, metal cornices, wood solariums; two porticoes removed after 1966 (not modelled). Front is west (-v); rear addition east is within/flagged beyond footprint.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 39.2, dist 0.8 m, area 572.7 m2; all other candidates >176 m score 0. 52.5 m length fits 19-bay facade at ~2.7 m/bay; depth 10.8 m.
Anchor = footprint ring vertex-mean (-77.93612685, 34.241149050000004), never the NRHP point
(-77.93619665899996, 34.241127739000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 52.5x10.8 m form on footprint axes
   (u at -94.6 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.
5. Fix round (stage 5): North-end solarium is now glazed panels in cream framing (front/rear/end, within the footprint) instead of a solid protruding block; centre front bay windows added above the door; later south addition, which lies within the rectangular footprint, is marked by a joint strip rather than protruding past the footprint. Judge stage-3 largest discrepancy addressed; awaiting re-judge.

Heights eave 15.0 m / total 15.8 m. Palette wall [0.55, 0.3, 0.24, 1],
roof [0.25, 0.25, 0.27, 1], accent [0.85, 0.82, 0.75, 1], texture brick.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 89000944 (NC tranche-3, independent judge J5)

Scores: 3.5/3.5/2.5/4.0/4.0 = 3.5
Verdict: HELD
Largest discrepancy: North-end solarium is a solid cream block with no glazing, and south/rear additions are not modelled
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

19-bay four-storey brick block on the 52.5 m footprint, raised basement, metal cornice, flat asphalt roof and regular sash rhythm are convincing, and removed porticoes are correctly absent. But the solarium feature fails as an unglazed accent box protruding on all sides, the centre front bay is blank above the door on every floor, rear/end 19/2-bay rhythms are invented, and documented additions are missing so massing is a plain slab. Brick/asphalt/concrete palette is well evidenced.

## Regression / detail check

Windows regular except the blank centre bay; no overlap. Silhouette: flat roof/cornice correct, solarium block is complexity without the defining glazed detail.

## Re-judge — stage 5 (NC tranche-3, independent re-judge RJ4)

Final scores: 3.5/4.0/3.0/4.0/4.0 = 3.7
Verdict: PASS
Largest discrepancy: The centred rear (east) addition is not modelled and the later south addition is only a vertical joint strip within the rectangle, so massing remains a plain slab; the solarium reads as a top-floor glazed band rather than a distinct section volume
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Evidence: README substitute NARA extract (NPS PDFs not-digitized placeholders, no NPS photos viewed), sculpt.py inspection, candidate.gltf bounds, and a render of candidate.gltf. Stage-5 fixes verified in code: north-end solarium is glazed panels in cream framing on front/rear/end within the footprint (solid protruding block gone, regular top-floor sash there suppressed), centre front bay windows added above the door on every floor, south addition joint marked without protruding past the footprint. Nineteen-bay four-storey brick block on raised basement with metal cornice, flat asphalt roof and regular 6/6-style sash rhythm is convincing; removed porticoes correctly absent. Rear/end rhythms remain partly invented.

Regression / detail check: No regression versus stage 3 — solarium glazing replaces complexity-without-detail, centre bay filled, windows regular with no overlap beyond proud solarium mullion framing. Silhouette: flat roof/cornice correct, no invented tower or ornament.
