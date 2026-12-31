---
nrhp_ref: '82002081'
name: First Baptist Church
state: arizona
county: maricopa
city: Phoenix
address: 302 W. Monroe St.
gers_id: 2a2fce13-1b4e-4573-898c-fa740de9da0a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07802719
lat: 33.45069754
eave_height_m: 15
total_height_m: 29
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002081
sculpt: sculpt.py
anchor:
  lon: -112.07802719
  lat: 33.45069754
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000d8333ad6fb045cc0382f4e7cb5b94040e6690aae03055cc09737876bb5b94040812ed0a403055cc080208a13a9b940406b2684b300055cc0271d401aa9b940407d6363b900055cc017f549eeb0b94040d0ee906200055cc0abb420efb0b94040ad46c03200055cc0e7ccd13eb1b94040d6c56d3400055cc0a4eb7882b3b9404055072fb0fd045cc08ca9aa86b3b94040f5e7ecaefd045cc04c080c48b1b940405bde0b82fd045cc04679e6e5b0b94040ae523019fd045cc0db38bde6b0b9404007567a12fd045cc07416ac27a9b9404020faa4c9fb045cc03255302aa9b940409156c6d0fb045cc02eef607ab1b94040c1ac50a4fb045cc0c3ae377bb1b940407febd4a6fb045cc03fc4ab51b4b94040447463d5fb045cc03fc4ab51b4b94040d8333ad6fb045cc0382f4e7cb5b94040
  bbox:
  - -112.0783496
  - 33.4504723
  - -112.077859
  - 33.450851
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002081 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/features candidate = candidate). Status held:
awaiting independent judge; no judge scores claimed.

## Evidence

Section 7: four-story Italian Gothic/Moderne church, main 92x138ft + west 2-story addition, 7-story square SE bell tower, red Spanish-tile gable roofs, red brick/tan stucco, stepped pilasters, 3 pointed-arch doorways, large pointed arch with rose window, tower paired pointed/rectangular windows, triplicate bell openings, hipped tile tower roof. Photos viewed. NPS Text+Photos fetched cache-first into cache-az8-5 (sequential,
no 429); Section 7 read, photos viewed. Mapillary not used — NPS evidence
sufficient (or, where flagged, substitute/inference stated above).

## Match decision

Chosen GERS `2a2fce13-1b4e-4573-898c-fa740de9da0a` v3, score 90.0, dist 0.0 m,
area 1195.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in margin63.8; footprint includes main+tower, west addition partial flagged.
Anchor = footprint ring vertex-mean (-112.07802719, 33.45069754), never the NRHP
point (-112.07825198699999, 33.45047415300007). Held/identity flags: complex partial flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u east, v north),
   roof form per nomination/photos, roofs covering every range.
2. Openings: dense regular flat strip-panel rhythm on modelled wall planes
   only, including secondary elevations; accent is dark glass only.
3. Refinement: documented palette/TEXTURE `brick`, bands/cornices,
   porches/porticoes/dormers/chimneys seated and attached as documented;
   pale inset flat roofs behind parapets where flat; lettering not modelled.

Heights eave 15 m / total 29 m from documented dimensions/storeys
and photo proportion. Gaps/inference flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

Stage 5 (fix round): stepped pilasters, brick main vs stucco addition/pilasters, hipped addition roof; length capped by footprint. Regression vs stage 3: no
complexity without evidence; openings panelized/attached on modelled
walls, accent dark glass, pale inset flat roofs, bbox in footprint
unless capped above. GERS/footprint/anchor unchanged.

## Judge reviews

# Judge — 82002081 First Baptist Church

Scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: stepped pilasters and red-brick/tan-stucco distinction missing; west addition/complex simplified
footprintProblem: complex

Independent judge (did not sculpt), tranche az8-5. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: Section 7 + photos: 4-storey Italian Gothic/Moderne main 92x138ft + west 2-storey addition, 7-storey SE bell tower, red tile gables, brick/stucco, stepped pilasters, 3 pointed doors, rose arch, triplicate bell openings, hipped tower roof. NPS Text/Photos from cache-az8-5 Section 7 + photos (77000237 text not digitized, photos+ACHP inference flagged).
Method: front + opposite renders of candidate.gltf compared with evidence/README palette; renderer ignores wall texture, so palette/TEXTURE scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE. Openings are visible in renders as dark accent panels.

Critique:
- Massing: nave gable, west addition and tall tower read well; main shorter than documented length, addition roof shard.
- Openings: pointed-arch rhythm, rose disc, paired tower and triplicate bell openings present and regular.
- Features: tower bands/hip cap; pilasters, pointed-arch tracery and entry detail simplified.
- Materials: single tan-brick TEXTURE merges red brick/tan stucco; red tile roof correct.
- Footprint: main+tower in footprint, west addition partial, capped 3.

Regression/detail check:
- candidate.gltf is byte-identical to rounds/stage-3.gltf (script==candidate); no stage-4 geometry change judged.
- Opening panels show bowtie/X triangulation in renders and accent is near-black dark glass (0.16,0.19,0.22), not pure black; regularity is generally good, defects above are count/placement, not random complexity.
- Checked bbox openings, detached elements, roof shards/roofless ranges, pale flat roofs, defining features (portico/tower/parapet/signage/chimneys/dormers as applicable), sparse secondary elevations, and model bbox against footprint/documented dims; specific failures are in Largest discrepancy/Critique, otherwise roofs cover ranges and elements are seated.
- No complexity added without evidence beyond generic secondary-elevation rhythm noted above; lettering/signage not modelled where noted.

## Re-judge (stage 5, separate agent, tranche az8-5)

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: west addition/complex simplified and brick-vs-stucco distinction weak in render; length capped by footprint
footprintProblem: complex

Method: stage-5 front + opposite renders vs cache-az8-5 evidence photos/Section 7 and README palette; renderer ignores texture, so materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings checked in sculpt.py. Candidate byte-identical to rounds/stage-5.gltf. Scores massing/roof, openings/bays, features, materials/color, footprint fit; pass mean>=3.5, none<3, footprint>=3, caps honest for complex/merged/assumptive identity.

Critique: Stepped pilasters added front/side, brick main vs stucco (trim) addition/pilasters coded, addition roof hipped. Bell tower, red tile gables/hip, pointed openings present; rose arch/triplicate bell openings panelised, material contrast barely legible (renderer ignores texture, palette from sculpt.py).

Regression/detail check: No regression vs stage 3: bbox unchanged, pilaster complexity documented; complex-partial cap holds footprint at 3. Opening panels show bowtie/X triangulation in renders (accent dark glass, not pure black); checked detached/floating elements, roof coverage/shards, signage/chimneys/dormers/portico/parapet as applicable, and bbox vs footprint/documented dims.
