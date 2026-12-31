---
nrhp_ref: '85002102'
name: Upper Twin Lakes School
state: idaho
county: kootenai
city: Silver Sands Beach
address: Twin Lakes Rd.
gers_id: 84298943-4533-464a-a44d-29af14b1cde0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.91148809999999
lat: 47.89457311111111
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002102
sculpt: sculpt.py
anchor:
  lon: -116.91148809999999
  lat: 47.89457311111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007b0b3554563a5dc0706a566c82f24740f1f3df83573a5dc088ac246882f247402d996379573a5dc0d7b738cf7df2474017abbcd3533a5dc04e3052de7df24740cfe451e0533a5dc0c9dd318683f24740ec25d75e553a5dc0b7a0528083f247406fa8ce59553a5dc09446713381f24740f26c4551563a5dc04148163081f247407b0b3554563a5dc0706a566c82f24740
  bbox:
  - -116.9115915
  - 47.8944644
  - -116.9113664
  - 47.8946388
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002102 — Upper Twin Lakes School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

Square 28x28ft one-story school on raised basement, 10x16ft wing from north end of west facade, pyramidal hipped roof with hipped dormer with two multi-light windows midway down front (south) slope, open hip-roofed porch over two-thirds of south facade on four clapboard piers, nine-tread stair, balustrade, seven 9/9 windows nearly covering east facade, five on west, multi-light window each side of nine-light glass-paneled front door with transom. Photo from southeast.

## Match decision

top candidate score30.0 dist10.0m area263.6m2 vs documented ~90m2+wing; merged outline, massing fills extent with porch/wing to edges. Chosen 84298943-4533-464a-a44d-29af14b1cde0 v4 score 30.0, dist 10.0 m,
area 263.6 m2. Anchor = footprint ring vertex-mean (-116.91148809999999, 47.89457311111111),
never the NRHP point (-116.91126490699997, 47.89440744600006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 4.6 m / total 8.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.93, 0.93, 0.91, 1], roof [0.55, 0.53, 0.5, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Inset documented 28x28ft (8.5m square) school plus 10x16ft wing inside 263.6m2 outline on low plinth, pyramidal roof lowered to 7.0m, hip-roofed porch over two-thirds of south facade on clapboard piers, seven east windows, front dormer seated in slope. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2.5/3.5/3/3/1.5 = 2.70
Verdict: HELD
Largest discrepancy: 263.6m2 outline vs 28x28ft school plus wing; pyramidal roof too tall and steep
footprintProblem: too-big
Final scores: 3.5/4/3.5/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Square school, seven-window east facade, porch piers/stair and front dormer read well, but pyramidal roof is an overhanging slab and inset sits in a 263.6m2 outline
footprintProblem: too-big
