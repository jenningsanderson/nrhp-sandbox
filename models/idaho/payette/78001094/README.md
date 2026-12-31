---
nrhp_ref: '78001094'
name: St. James Episcopal Church
state: idaho
county: payette
city: Payette
address: 1st Ave., N. and 10th St.
gers_id: 86e886f7-d619-4076-9976-df35d91f0e0d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.931468
lat: 44.07623133333333
eave_height_m: 4.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001094
sculpt: sculpt.py
anchor:
  lon: -116.931468
  lat: 44.07623133333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d32f116f9d3b5dc0f6285c8fc20946408b4f01309e3b5dc0f6285c8fc20946408b4f01309e3b5dc092cb7f48bf0946409274cde49b3b5dc092cb7f48bf0946409274cde49b3b5dc0c5707500c4094640d32f116f9d3b5dc0c5707500c4094640d32f116f9d3b5dc0f6285c8fc2094640
  bbox:
  - -116.93153
  - 44.07615
  - -116.93139
  - 44.076294
footprint_problem: unsure-match
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001094 — St. James Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Gothic-style brick church; gabled roof with triangular stained-glass dormers (mock clerestory) and white shingled belfry at front rising from two buttress-like piers framing a large stained-glass Gothic window containing a rose window; brick buttresses accent corners and demarcate four side bays, each with stained-glass lancet window; wood/plaster interior open ceiling intact; rear chapel added mid-1950s, front doors replaced. Photo viewed front and side from southwest: steep shingle roof, four triangular dormers on south slope, white belfry with louvered openings and small spire, lancet side windows, entry steps.

## Match decision

Chosen 86e886f7 v2, score 35.1, dist 4.9 m, 160.3 m2 L-shaped footprint 11.2x15.9 m — nave plus rear chapel at documented modest scale, front (south gable/belfry) toward 1st Ave. Rejected top candidate 1a04df59 (score 37.7, 523.9 m2 merged complex west/north — area absurd vs the modest church in text/photo) and 5cbefb01 (133 m2, 17.4 m east neighbour). Assumptive reassignment by size/form; confidence medium.
Anchor = footprint ring vertex-mean (-116.931468, 44.07623133333333), never the NRHP point
(-116.93155712799995, 44.07611026100005). Match confidence: medium (assumptive; nearest merged complex rejected by area).

## Model / stages / palette / heights

1. Massing: 11.2x15.9 m brick nave, steep gable ridge N-S, white belfry tower at south front, lower rear chapel north-east.
2. Openings: four lancet (gothic) side windows each side, large front Gothic window + rose disc, triangular dormers on roof slopes, entry door south-west.
3. Refinement: brick buttresses at bay divisions/corners, belfry louvers/spire/cross, entry steps/rails.

Heights eave 4.6 m / total 9.8 m: Nave eave 4.6m/ridge 8.6m, belfry total 9.8m from photo proportion; Overture height 4.28m approx eave.
Wall [0.56, 0.32, 0.24, 1], roof [0.3, 0.27, 0.25, 1], accent [0.9, 0.88, 0.82, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. white louvered belfry seated on front ridge with slatted gothic louvers and spire/cross, large front Gothic window with rose disc between buttress piers, triangular-reading gothic dormers seated into both slopes, side lancets/buttresses; unsure-match cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Tall two-tier white louvered belfry astride the front ridge (lower paired lancets, upper louvered gothic openings with slats, cornice, steep spire with white gablets and cross, total 12.6 m); four triangular stained-glass dormers per roof slope flush in the slope plane; floating stray lancet past the rear chapel removed (side lancets now nave-only, chapel lancets seated on chapel walls). Unsure-match cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: White belfry is a pyramid cap without the tall louvered tower, triangular stained-glass dormers are tiny dots, and the large front Gothic/rose window is not legible; footprint identity is an assumptive reassignment, capping fit.
footprintProblem: unsure-match

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/2.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: White belfry is still a pyramid cap without the tall louvered tower, the four triangular stained-glass dormers are absent, and a detached floating window/shape appears in two rotations; assumptive footprint reassignment caps fit.
footprintProblem: unsure-match
Regression: Regression vs stage-3: triangular dormers (tiny dots at stage-3) are now absent; front Gothic window and lancets improved, floating stray geometry pre-existing at stage-3 and still present.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Tall white louvered belfry with spire/cross and four triangular dormers per slope are now present, but dormers read as flat black triangles flush in the roof versus raised white-trimmed dormers, the front Gothic window lacks rose division and the white-shingled front gable, and the assumptive footprint reassignment caps fit.
footprintProblem: unsure-match
Regression: No regression vs stage-5: belfry tower and triangular dormers restored and no floating stray geometry visible in the four rotations; footprint cap unchanged.
