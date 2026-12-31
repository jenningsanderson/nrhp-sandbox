---
nrhp_ref: 86003241
name: Bancroft, Timothy, House
state: new-hampshire
county: cheshire
city: Harrisville
address: N side of access road to Mosquitobush, off Tolman Pond Rd.
gers_id: 1de3104e-43c2-470d-a560-de8eb09ba4fa
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-10): Chosen GERS `1de3104e-43c2-470d-a560-de8eb09ba4fa`
  v4, score 13.2, dist 26.8 m, area 111.3 m², sources Microsoft ML Buildings. Assumptive,
  identity_held flagged. Anchor = footprint ring vertex-mean (-72.09902071666666,
  42.96507183333333), never the NRHP point... footprint fit 2 (JUDGE, mean 3.6 HELD)'
lon: -72.09902071666666
lat: 42.96507183333333
eave_height_m: 5.5
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003241
sculpt: sculpt.py
anchor:
  lon: -72.09902071666666
  lat: 42.96507183333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001b1a0577560652c0e58e4825867b45404c76c7bd540652c086fcd8c9857b454052369b7d540652c0a8b2de5e887b45409d96c4fe570652c04f95ef19897b4540c1278c1c580652c01a6ec0e7877b45407b0b3554560652c0d21d1f88877b45401b1a0577560652c0e58e4825867b4540
  bbox:
  - -72.0991279
  - 42.9650204
  - -72.0989069
  - 42.9651215
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-10): Chosen GERS `1de3104e-43c2-470d-a560-de8eb09ba4fa`
    v4, score 13.2, dist 26.8 m, area 111.3 m², sources Microsoft ML Buildings. Assumptive,
    identity_held flagged. Anchor = footprint ring vertex-mean (-72.09902071666666,
    42.96507183333333), never the NRHP point... footprint fit 2 (JUDGE, mean 3.6 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003241 — Bancroft, Timothy, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 / survey text read; Photos PDF p.1 viewed)

Evidence read/seen: NPS Text (Harrisville survey IP-12 + continuation) + Photos p.1 viewed. Large red clapboard dwelling, southern exposure, north side of Mosquitobush access road. Easternmost smaller older (1785) two-story section with leanto, center chimney in sharply peaked roof; west larger mid-19th-c. 2.5-story gable-end-to-road Greek Revival section added perpendicular, sidehall plan, covered entry in righthand bay, symmetrical 6/6 fenestration, very wide cornerboards, pronounced overhanging eaves. Photo: taller west gable section left, lower east section with center chimney and east leanto right, bush obscures fronts.
MATCH assumptive identity_held: candidate 1de3104e dist26.8m score13.2, 111.3m2 L footprint = east block 8.7x8.8m + west strip 9.0x4.1m set back north, converging with two-section perpendicular plan and north-side/southern-exposure location; same GERS is 75.2m from Wildwood Cottage (south side) and is rejected for that ref, assigned here. West depth may be ML-truncated, flagged. Anchor=footprint ring vertex-mean.

## Match decision

Chosen GERS `1de3104e-43c2-470d-a560-de8eb09ba4fa` v4, score 13.2, dist 26.8 m,
area 111.3 m², sources Microsoft ML Buildings.
Assumptive, identity_held flagged.
Anchor = footprint ring vertex-mean (-72.09902071666666, 42.96507183333333), never the NRHP point
(-72.09857366499995, 42.96510565500006). Mapillary not used — NPS text/photos sufficient.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -8.0°), roof form per nomination/photo.
2. Openings/features: doors, windows, dormers per text/photo.
3. Refinement: bands/cornerboards, chimneys, steps/porch trim as documented; lettering not modelled.
5. Fix round (stage-5): west Greek Revival section rebuilt at full 8.8 m depth with south gable front aligned with east front (was 4.1 m north strip set back 4.7 m; extends south of ML-truncated L footprint, flagged), regular symmetrical fenestration, covered entry at righthand bay, wide cornerboards, chimney brick-red (was white). Judge 2/3/3/3/2=2.6 HELD, footprintProblem unsure-match.

Heights eave 5.5 m / total 8.0 m. Eave 5.5m (west 2.5-story section)/total 8.0m from documented section heights and photo proportion; east eave 4.7m.
Wall [0.5, 0.2, 0.16, 1], roof [0.4, 0.38, 0.35, 1], accent [0.92, 0.91, 0.88, 1], clapboard texture.

## Judge reviews

# Judge review — 86003241 Bancroft, Timothy, House
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Rebuild west Greek Revival section at full depth/front alignment; current 4.1 m-deep north strip set back 4.7 m distorts plan.
footprintProblem: unsure-match
Red two-section house with lower east block, leanto, center chimney and taller west gable section is broadly indicated.
West section is modelled as a narrow 8.95x4.1 m strip, far shallower than photo/survey section and badly set back from east front.
6/6-style fenestration and covered entry are present, but bay rhythm follows the distorted strip; chimney is white accent, not brick.
L-footprint convergence is weak given depth mismatch; assumptive identity/footprint not yet defensible.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Verify identity/footprint: the full-depth west section now deliberately extends south of the ML-truncated L outline.
footprintProblem: unsure-match
West Greek Revival section rebuilt at 8.8 m depth with front aligned to the east section, covered entry in the righthand bay, wide cornerboards, regular symmetrical fenestration and brick chimney all match text/photo; no regression vs stage 3.
Large improvement 2.6 to 3.6 in form, but held because footprint fit remains 2 on the weak assumptive match.
