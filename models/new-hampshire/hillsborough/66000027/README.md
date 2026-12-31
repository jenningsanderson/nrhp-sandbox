---
nrhp_ref: 66000027
name: Pierce, Franklin, Homestead
state: new-hampshire
county: hillsborough
city: Hillsborough
address: 3 mi. W of Hillsborough on NH 31
gers_id: bbe1ad50-196f-4915-b637-e8d7cfffe954
overture_version: 2
status: held
lon: -71.950200183
lat: 43.116297917
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000027
sculpt: sculpt.py
anchor:
  lon: -71.950200183
  lat: 43.116297917
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000645c7171d4fc51c0e6965643e28e4540accf8bc9d1fc51c0702aad1adf8e454089a02067d0fc51c08dadb195e18e4540ef7f3628d0fc51c03953324ae18e45402bfa4333cffc51c04ab8eb00e38e45405b25581ccefc51c0a41d92b5e18e4540d9d6aab8ccfc51c07fdf1a33e48e4540ea27f796cdfc51c0a39b583be58e45405bdda0accefc51c0dfd3e649e38e45407edef9eacffc51c014573ac4e48e4540896f7209d1fc51c04557d8c2e28e4540769f88ead2fc51c05b79c9ffe48e4540645c7171d4fc51c0e6965643e28e4540
  bbox:
  - -71.9504665
  - 43.1161836
  - -71.9499952
  - 43.1163706
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-2): assumptive merged house+wing+barn
  complex footprint, polygon-overlap 1.00 but NRHP point 77.1m NE; subdivision assumed,
  footprint fit 3 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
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
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-2): assumptive merged
    house+wing+barn complex footprint, polygon-overlap 1.00 but NRHP point 77.1m NE;
    subdivision assumed, footprint fit 3 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000027 — Pierce, Franklin, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 3/4/3/4/3 = 3.40 HELD, merged footprint; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1804 2-story frame/clapboard main block, hipped roof, 2 interior chimneys, paneled center doorways west(front)+south with 5-light transoms/pilasters/entablature/pediment, 12/12 sash with louvered blinds west+south; SE rear 2-story gabled wing 1 chimney 12/6+12/9 sash, small square gable wellhouse south of wing, 1-story shed to broad gable barn. Photo1 west+south elevations + barn west front viewed.

## Match decision

assumptive identity_held: polygon-overlap 1.00 but NRHP point 77.1m NE; footprint is merged house+wing+barn complex, no nearer candidate. Chosen GERS `bbe1ad50-196f-4915-b637-e8d7cfffe954` v2, score 30.0,
dist 77.1 m, area 321.5 m². Anchor = footprint ring vertex-mean
(-71.950200183, 43.116297917), never the NRHP point [-71.94957859624287, 43.116978979024566].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (frame u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, steps, finials/clocks as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Wellhouse pyramid replaced with documented square gable roof; louvered blinds completed on west+south both floors; south pediment and west/south door pilasters added. Merged-footprint subdivision remains assumed as modelled: main block u-20..-6, SE wing u-6..3, shed u3..5.5, barn u5.5..16.5, wellhouse south of wing — proportions from merged outline, not independently verified.

Heights eave 6.2 m / total 8.6 m from nomination
form/story count and photo proportion (documented tower heights where stated).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 66000027 Pierce, Franklin, Homestead
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify merged house+wing+barn footprint subdivision against plan/photo; main block proportions and barn/wing orientation are assumed from the merged outline.
footprintProblem: merged
Assumptive identity: polygon overlap 1.00 but NRHP point 77.1m NE; footprint merges house, wing and barn with no nearer candidate.
Hipped-roof 2-storey clapboard main block, centre doors west and south, 12/12-style sash rhythm and two interior chimneys match Section 7.
SE gabled wing with chimney, shed link, broad-gable barn and wellhouse are present, but wellhouse gets a pyramid roof instead of documented square gable roof.
Louvered blinds only partly modelled on south; pedimented door surrounds are simplified to slabs.
White clapboard/dark roof/dark blinds palette is correct.

## Re-judge after stage 5
Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: South louvered blinds are single boxes centred on the sash, occluding it instead of flanking pairs; merged house/wing/barn subdivision remains assumed.
footprintProblem: merged
Wellhouse now has the documented square gable roof and door pilasters were added, but the south-blind regression offsets that gain.
West blinds flank correctly and window rhythm/massing are otherwise unchanged from stage 3; no other complexity added.
Net regression vs prior 3.40, driven by openings; identity/footprint still merged and unverified.
