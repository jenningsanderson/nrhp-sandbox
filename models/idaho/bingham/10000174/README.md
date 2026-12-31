---
nrhp_ref: '10000174'
name: Lincoln Creek Day School
state: idaho
county: bingham
city: Fort Hall
address: Rich Ln., eight mi. SE of St. Hwy. 91
gers_id: 26722128-b86a-429e-8117-5d85d410fb58
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.2038919
lat: 43.188634333
eave_height_m: 3.6
total_height_m: 6.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000174
sculpt: sculpt.py
anchor:
  lon: -112.2038919
  lat: 43.188634333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f99e91080d0d5cc0fe1c305926984540f234aa1d0f0d5cc0521b8b5c26984540e613c31f0f0d5cc0b28b587a23984540cb9c2e8b090d5cc04d501e7123984540a21d8189090d5cc0f931e6ae25984540c4fefc080d0d5cc00a6fc5b425984540f99e91080d0d5cc0fe1c305926984540
  bbox:
  - -112.2040481
  - 43.1885816
  - -112.2037071
  - 43.1886707
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000174 — Lincoln Creek Day School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1937 Lincoln Creek Day School: one-story clapboard on 3ft concrete foundation, faces south, school + attached teacher quarters west with varying setbacks/roof heights, gabled+hipped wood-shingle roof, eyebrow dormers, three brick chimneys, concrete stairs. Photo 1 viewed: two roof masses, porch/steps, boarded openings.

## Match decision

Top candidate score 90 point-in-footprint, area 231.4m2, 27.6x9.7m. Rejected distant candidates.
Match confidence: high. Chosen GERS 26722128-b86a-429e-8117-5d85d410fb58 v4, score 90.0, dist 0.0m, area 231.4m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.203891900, 43.188634333), never the NRHP point [-112.20384657499994, 43.188596748000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.7x9.7 m model on footprint axes (u at 179.7°, centre offset -1.2,0.9 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 5.9 m from nomination form, documented dimensions and photo proportion.
Wall [0.92, 0.9, 0.84, 1], roof [0.4, 0.34, 0.28, 1], accent [0.55, 0.28, 0.2, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. school and teacher-quarters as separate masses with setback/link, eyebrow dormers seated in slope, entry porches/columns/concrete stairs, boarded vs sash openings plain. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Long faces completed: six sash/boarded openings on school front, three on quarters front, six seated on school rear wall plus quarters rear pair (no floating back windows); eyebrow dormers widened; roof overhangs narrowed. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 10000174 Lincoln Creek Day School

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Two school/quarters masses flattened into one long bar with sparse X openings; eyebrow dormers, porches and boarded window rhythm of photos barely read
footprintProblem: none

Long one-story clapboard form, chimneys and foundation are broadly right and footprint match is point-in-footprint, but varying setbacks/roof heights, concrete stairs and south-face bay rhythm are weak. Openings are X-marked rather than sash/boarded.

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: School/quarters masses, eyebrow dormer, porches/stairs now separate vs stage-3, but long faces still sparse vs boarded/sash rhythm in photos and roofs over-broad
footprintProblem: none

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Long-face sash/boarded rhythm fuller and eyebrow dormers wider vs stage-5, but roofs still over-broad, setbacks/porches/stairs weak and openings partly triangular/sparse
footprintProblem: none
