---
nrhp_ref: '89000128'
name: US Post Office--Blackfoot Main
state: idaho
county: bingham
city: Blackfoot
address: 165 W. Pacific
gers_id: 86abf1e9-9b7c-4b2a-9f92-6acc3589a214
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.345672775
lat: 43.190749325
eave_height_m: 8.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000128
sculpt: sculpt.py
anchor:
  lon: -112.345672775
  lat: 43.190749325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005700f84c1b165cc099d711876c9845409d723bea1e165cc0aeab13e170984540d02e3ab423165cc08964236b68984540551c621720165cc00850f811649845405700f84c1b165cc099d711876c984540
  bbox:
  - -112.3459292
  - 43.1905539
  - -112.3454163
  - 43.1909448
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

# 89000128 — US Post Office--Blackfoot Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Blackfoot Main Post Office 1936-39: two-story Art Deco, central five-bay salient with paired/single flat pilasters, fluted V-channel brick, stylized-foliage capitals, zigzag belt course, carved eagle stone panel over central double doors (lettering/eagle not modelled), granite steps with lantern buttresses, hinged metal sash + transoms, copper spandrels, stepped corner wings, identical east/west sides with three-bay salients, one-story rear addition set back ~10ft in buff brick/concrete with loading bays. Photo: monumental brick block, vertical window strips, stepped wings, rear addition left.

## Match decision

Top candidate score 55.5, dist 0.8m, name 'US Post Office', area 859.0m2. Rejected library/neighbours.
Match confidence: high. Chosen GERS 86abf1e9-9b7c-4b2a-9f92-6acc3589a214 v2, score 55.5, dist 0.8m, area 859.0m2, evidence ['dist 0.8m', "name-sim 0.65 'US Post Office'"].
Anchor = footprint ring vertex-mean (-112.345672775, 43.190749325), never the NRHP point [-112.34589974699998, 43.19066006000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.3x23.2 m model on footprint axes (u at 50.3°, centre offset -0.0,-0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.8 m / total 9.5 m from nomination form, documented dimensions and photo proportion.
Wall [0.72, 0.6, 0.48, 1], roof [0.45, 0.45, 0.46, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. five-bay central salient, fluted pilasters, zigzag belt course, eagle panel, granite steps/lantern buttresses, stepped wings, side salients, rear loading addition. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Vertical window strips continuous and wider with copper spandrels; side salients now project clear of side walls with seated strip windows both levels; eagle panel enlarged with plain spread-wing panels; pilasters and zigzag belt course boldened. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 89000128 US Post Office--Blackfoot Main

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 2/2/2/2/4 = 2.4
Verdict: HELD
Largest discrepancy: Plain slab box; five-bay central salient, fluted pilasters, zigzag belt course, eagle panel, granite steps and stepped wings missing
footprintProblem: none

Footprint match is confident and rear addition is hinted, but render is a beige warehouse with sparse X windows instead of the monumental Art Deco brick facade in photos. Vertical window strips do not read.

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Five-bay salient, pilasters, zigzag course, steps, stepped wings and rear addition improved vs stage-3 slab, but vertical window strips/side salients/eagle panel still weak
footprintProblem: none

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Wider vertical strips, projecting side salients and eagle panel improved vs stage-5, but front reads three strips not five-bay salient, pilasters/zigzag weak and height low
footprintProblem: none
