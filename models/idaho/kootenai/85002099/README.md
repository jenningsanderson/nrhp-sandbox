---
nrhp_ref: '85002099'
name: Pleasant View School II
state: idaho
county: kootenai
city: Pleasant View
address: Pleasant View Rd.
gers_id: 896fbbd3-22fa-4b01-874f-96461d313d4c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00242785555555
lat: 47.69072277777778
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002099.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002099.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002099
sculpt: sculpt.py
anchor:
  lon: -117.00242785555555
  lat: 47.69072277777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005899df1f25405dc0f3284b636ad84740f8b5e4a727405dc081391f436cd84740e547574428405dc03a79ecc26ad84740d3c2c0ce28405dc028c643296bd84740d3a81b8329405dc0c4622f6f69d847407ad67fe728405dc01edc42fc68d84740e5e5fa8829405dc0b3a1517067d84740b020281227405dc0738ae99d65d847405899df1f25405dc0f3284b636ad84740
  bbox:
  - -117.0025351
  - 47.6906011
  - -117.0022659
  - 47.6908039
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002099 — Pleasant View School II

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

Two-story 35x60ft school, concrete block/red brick/stucco/poured concrete, low hipped main and porch roofs metal-covered, enclosed cupola-like belfry with flagpole at center, covered enclosed front (south) porch at upper level center, windows in groups of three, red brick trim like rusticated quoins, projecting string course, lower+upper classrooms. Photo from northwest.

## Match decision

point-in-footprint score90 area259.3m2 vs documented ~195m2; diagonal merged outline, massing fills extent, porch/belfry placement from text/photo. Chosen 896fbbd3-22fa-4b01-874f-96461d313d4c v4 score 90.0, dist 0.0 m,
area 259.3 m2. Anchor = footprint ring vertex-mean (-117.00242785555555, 47.69072277777778),
never the NRHP point (-117.00236310199995, 47.690646865000076).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 35 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.88, 0.87, 0.84, 1], roof [0.62, 0.64, 0.65, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Inset documented 35x60ft two-story block (17x10.7m) inside merged outline on low plinth, enclosed upper porch with open dark arch framed by trim jambs/stepped arch (no sash glazing), belfry given arched openings on four faces under pyramid cap and flagpole, window groups of three. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3.5/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: Merged outline makes block far too deep; belfry blank and open entry arch glazed shut
footprintProblem: too-big
Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Regression vs stage-3: enclosed porch arch is a black rectangle with stair lost and belfry shrunk to a nub vs photo's prominent cupola; hip roof too steep for the low documented roof
footprintProblem: too-big
