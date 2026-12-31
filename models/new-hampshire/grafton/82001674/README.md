---
nrhp_ref: 82001674
name: Burt--Cheney Farm
state: new-hampshire
county: grafton
city: Bethlehem
address: US 302
gers_id: 8976cbcb-a149-4824-9c13-8466ce1bec72
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-1): assumptive farm-complex match score
  34.8 polygon-overlap 35.2m, no name/address convergence; garage/soap house unmodelled,
  dairy siting schematic, footprint fit 2 (JUDGE)'
lon: -71.756864
lat: 44.2924533
eave_height_m: 2.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001674
sculpt: sculpt.py
anchor:
  lon: -71.756864
  lat: 44.2924533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d797b6c972f051c0a437dc476e254640787874c872f051c00f64986e6d2546407a7313106ef051c05d5d047c6d2546407bbbca7f6df051c074c7ac286f254640d95e0b7a6ff051c0bb59cd8470254640a3bbda4070f051c091da1f83702546403705e8ad70f051c0fd7ca53d6f254640c68b852172f051c050bd7f3d70254640d797b6c972f051c0a437dc476e254640
  bbox:
  - -71.7570061
  - 44.2924021
  - -71.7566833
  - 44.2924963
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
    noted, iteration continues; identity_held (grafton-1): assumptive farm-complex
    match score 34.8 polygon-overlap 35.2m, no name/address convergence; garage/soap
    house unmodelled, dairy siting schematic, footprint fit 2 (JUDGE)'
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001674 — Burt--Cheney Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

c.1817 1.5-story Cape 5x4 bays, gable roof simple molded cornice brief returns, massive central chimney 4x4ft at roof, 6/6 sash panelled front door, 1-story shed projections gable ends, rear dormer, large c.1845 gable wing NE corner; outbuildings dairy 12x20ft, building4, garage 15x40ft saltbox, soap house, stone wall along US302. Photo: white cape 5-bay front center door paired shuttered windows, big central chimney, stone wall, shed/wing right.

## Match decision

Chosen top 8976cbcb score 34.8 polygon-overlap 1.00 dist 35.2m; elongated 25.7m outline = main cape + NE wing + end sheds. Rejected 330fdcc6 (114m2 NW) as outbuilding (dairy/garage scale). Outbuildings not modelled. identity_held: farm complex, no name/address convergence beyond polygon.
Chosen GERS `8976cbcb-a149-4824-9c13-8466ce1bec72` v4, score 34.8, dist 35.2 m,
area 200.8 m², name None, sources Microsoft ML Buildings.
Identity: assumptive identity_held (score 34.8 polygon-overlap, 35.2m; main house+wing).
Anchor = footprint ring vertex-mean (-71.7568640, 44.2924533), never the NRHP point
(-71.75632974866662, 44.292642783000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): wing shrunk and lowered (eave 2.7/ridge 5.0 vs Cape 2.9/5.7, shorter plan) so it no longer dominates the Cape, wing chimney lowered below the massive central Cape chimney; stone wall added along the road front with gap at the door path; dairy outbuilding (12x20 ft) modelled detached schematic — garage/soap house still unmodelled; identity remains held. Regression check: 5-bay Cape front unchanged, wing windows regular.

Heights eave 2.9 m / total 6.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001674 Burt--Cheney Farm
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Assumptive farm-complex match; wing dominates the Cape and outbuildings/stone wall are missing.
footprintProblem: unsure-match
1.5-story Cape, five-bay front, center door and massive central chimney are present.
Wing windows/dormer are regular, but wing is taller/larger than the main Cape in the model.
White clapboard palette fits; shed projections and rear dormer are only partly expressed.
Polygon overlap alone does not prove which farm buildings these are; identity held.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Assumptive farm-complex identity unverified; garage/soap house still unmodelled and dairy siting schematic.
footprintProblem: unsure-match
Improvement on prior 3.2: wing shrunk/lowered below Cape with lower chimney, stone wall with door gap and 12x20 ft dairy added.
Five-bay Cape front unchanged/regular, no regression; held on identity/complex completeness.
