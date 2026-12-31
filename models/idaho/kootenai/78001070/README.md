---
nrhp_ref: '78001070'
name: Clark House
state: idaho
county: kootenai
city: Clarksville
address: On Hayden Lake
gers_id: 99e25efc-84b8-4202-87ba-348add910e5d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: medium
lon: -116.726136764
lat: 47.756195668
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001070
sculpt: sculpt.py
anchor:
  lon: -116.726136764
  lat: 47.756195668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000093d8ff4a782e5dc099df1fa5c8e0474028afdf5d782e5dc0cf3a996ec8e0474051459671782e5dc07c708802c7e0474058c3ea34772e5dc0f9bf7ee3c6e04740cfdfdffb762e5dc0fa916cbfc6e04740edcd14df752e5dc0cadfbda3c6e04740acc77dab752e5dc0fe42345fcae0474047bdf1ff742e5dc0448d9d4bcce04740ee71f096752e5dc0f71d68aacce0474035385b8a752e5dc02ce97294cde04740038ea960792e5dc03c3487ffcfe0474003a216397a2e5dc0026ac592cde047408c12f4177a2e5dc00e74a37ecde04740969a98897d2e5dc0f0880ad5cde0474037339f187e2e5dc0259ccc2ecee047401e053ef57e2e5dc0c7574cb6cbe04740af27ba2e7c2e5dc0e6762ff7c9e0474038256ab37b2e5dc03f462f59cbe0474027a9a7ea792e5dc0dadce22bcbe04740fd9fc37c792e5dc0743f4c67cce0474034187ecb772e5dc0eb47d455cbe047400a230736782e5dc0b620a523cae0474093d8ff4a782e5dc099df1fa5c8e04740
  bbox:
  - -116.7264989
  - 47.756062
  - -116.7258911
  - 47.7563476
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001070 — Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

two-story reinforced concrete American Colonial residence, main gable-roofed section six bays central double door, two hipped wings rear corners 45deg three bays, pergolaed porch left, 9/9 sash, second shutters, three steep gabled dormers slate roof, Palladian-like round-arched windows either end second hallway. Photo from north front, dormers/chimneys/wing/pergola.

## Match decision

candidate dist5.2m complex 607m2 outline; main+wings inset, south-east merged fabric demoted; no name on outline.
Anchor = footprint ring vertex-mean (-116.726136764, 47.756195668), never the NRHP point
(-116.72616882499995, 47.75609504200003). Overture 2026-12-16.0, GERS 99e25efc-84b8-4202-87ba-348add910e5d v4,
score 34.8, dist 5.2m, area 606.9m2.
footprintProblem: too-big. Identity confidence: medium.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 6.6 m / total 9.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.83, 0.82, 0.79, 1], roof [0.29, 0.33, 0.39, 1], accent [0.10, 0.14, 0.18, 1], texture stone.
Gaps: wing angle simplified to orthogonal lower wings; merged fabric demoted. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

45-degree hipped wings rebuilt as rotated prisms at rear corners (11m long, hipped roofs, 3-bay windows on diagonal faces); main shortened 30->24m six-bay bar; demoted fabric shrunk/lowered to 1.2m; pergola open beams; chimneys embedded.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: 45-degree hipped wings made orthogonal in an overlong bar; demoted slab, medium identity
footprintProblem: too-big
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 45-degree wings read as detached houses and pergola as loose sticks; oversize outline, medium identity
footprintProblem: too-big
