---
nrhp_ref: '85002101'
name: Rose Lake School II
state: idaho
county: kootenai
city: Rose Lake
address: Queen St. and ID 3
gers_id: 9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.47373440000001
lat: 47.538621133333336
eave_height_m: 4.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002101
sculpt: sculpt.py
anchor:
  lon: -116.47373440000001
  lat: 47.538621133333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003526c45c521e5dc09694bbcff1c447401607e11b541e5dc055d33fd2f1c447400be6f91d541e5dc015f02197eec447401239d8f6511e5dc056b19d94eec447407d7901f6511e5dc0bb2e579aefc4474073220be24d1e5dc0d3702596efc4474055c444de4d1e5dc0c47c7901f6c4474077e73f5a521e5dc041fa8106f6c447403526c45c521e5dc09694bbcff1c44740
  bbox:
  - -116.4738841
  - 47.5385309
  - -116.4735027
  - 47.5387581
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002101 — Rose Lake School II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

54x63ft wood-frame school, front/rear entry wings and attached lunchroom, gently pitched east-west ridged-hip main roof with swept windowless dormers centered on lower north/east/west slopes, second hipped roof over front entry wing, smaller steep gable dormer with paneled fan over front entry, open balustraded belfry offset toward front of gable ridge, brick chimney toward back, shed roof over front porch and hallway to lunchroom, asphalt roll roofing, three-sided bay entry with transom, window banks covering two-thirds of east/west facades, painted clapboard. Photo from southeast.

## Match decision

top candidate score27.8 dist12.2m area539.2m2 merged complex outline incl lunchroom; massing fills outline blocks. Chosen 9ca290bb-8d5c-410a-a4e1-e41f8ee1d5fb v2 score 27.8, dist 12.2 m,
area 539.2 m2. Anchor = footprint ring vertex-mean (-116.47373440000001, 47.538621133333336),
never the NRHP point (-116.47350182099996, 47.53886808800007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 4.0 m / total 7.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.72, 0.7, 0.66, 1], roof [0.45, 0.44, 0.42, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

54x63ft historic school dominant inside 539m2 merged complex on low plinth; lunchroom and rear wing demoted to low masses, swept windowless dormers rebuilt as wall cheeks with thin caps seated in slopes (not solid roof slabs), denser east/west window banks, open balustraded belfry on posts. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: 539m2 merged complex; swept dormers are solid roof slabs and window banks too sparse
footprintProblem: too-big
Final scores: 3/3.5/3/2.5/2 = 2.80
Verdict: HELD
Largest discrepancy: Window banks denser and dormers seated, but swept dormers still read as roof boxes, belfry is barely legible, and dark roof slab plus 539m2 merged complex dominate
footprintProblem: too-big
