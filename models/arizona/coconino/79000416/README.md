---
nrhp_ref: '79000416'
name: Riordan Estate
state: arizona
county: coconino
city: Flagstaff
address: 2 Kinlichi Knoll
gers_id: 7d43d1cb-f6c6-4cbe-b88e-c77b390119d7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.65960723
lat: 35.18731671
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000416
sculpt: sculpt.py
anchor:
  lon: -111.65960723
  lat: 35.18731671
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000008df161f632ea5bc0162de521f897414064bd079e31ea5bc0ae69392bfd974140aa1bde6234ea5bc02a6b4029ff9741402c6d270035ea5bc031900cdefc974140974bf44336ea5bc09d18ed4cfc9741403227c34c36ea5bc0671998cbfc974140fbab6cc438ea5bc04f4d9363fc97414054afb6bd38ea5bc0854ce8e4fb974140301b536639ea5bc0c1da62c8fb9741403b95c2723aea5bc0e967452ffe974140c9a2fa183dea5bc003b68311fb974140fa8b8f053bea5bc094540152f6974140a7a7d94d3aea5bc0bde71b2cf797414089bfdcdd39ea5bc0d5e76a2bf697414066d58cb138ea5bc099f7938cf7974140013b922639ea5bc063b0879bf8974140bfd8d6aa38ea5bc021a7542ef997414084dacaa637ea5bc075d3c155f997414037e15e9937ea5bc051459671f89741400e09298936ea5bc0f86f5e9cf897414091a2299636ea5bc063c4f473f9974140bb83335335ea5bc098a9a4a9f997414098512cb734ea5bc01ba26538f9974140df45a9ce34ea5bc07b4e7adff89741402754cb3134ea5bc0bc85bf70f8974140b0c4a81034ea5bc0c847e6ecf89741408df161f632ea5bc0162de521f8974140
  bbox:
  - -111.6599791
  - 35.1872
  - -111.6592784
  - 35.1874744
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000416 — Riordan Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: stage-5 fix round az6-0 awaiting re-judge.

## Evidence

Riordan Estate/Mansion: twin two-story wings angled from central core, log first floor, shingle/plank second, stone foundations and massive stone porch columns/arches, steep gabled roofs, stone chimneys, varied windows. Text+photo viewed; gate house not modelled.

## Match decision

Chosen GERS `7d43d1cb-f6c6-4cbe-b88e-c77b390119d7` v2, score 78.8, dist 6.7 m,
area 931.3 m², name 'Riordan Mansion', sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 6.7m', 'polygon-overlap 1.00 of footprint', "name-sim 0.62 'Riordan Mansion'"]. complex: 2 contributing buildings; mansion modelled, gate house excluded.
Anchor = footprint ring vertex-mean (-111.65960723, 35.18731671), never the NRHP point [-111.65967383641721, 35.187189286220146].
Modelled rect 44.8×19.1 m on footprint PCA axes (u at 5.3°), front at +v.

## Model / stages / palette / heights

1. Massing: explicit blocks/roofs in sculpt.py Stage 1, rooted in footprint.
2. Openings: regular bay rhythm on modelled walls only (front 10, sides 4, floors [(0.9, 2.9), (4.0, 5.9)]).
3. Refinement: defining features/porches/sign bands/chimneys only as documented in Evidence; lettering not modelled.
Palette wall [0.34, 0.24, 0.17, 1] / roof [0.3, 0.26, 0.22, 1] / accent [0.58, 0.52, 0.45, 1], texture clapboard — from documented materials, not generic tan.
Heights eave 6.4 m / total 9.8 m from nomination stories/dimensions + photo proportion.
Gaps: unseen elevations follow documented rhythm; complex/merged/identity flags above. Mapillary not used — NPS text/photos used (or labelled not digitized).

## Stage 5 (fix round az6-0, responding to JUDGE.md)

twin wings steepened to true steep gables (ridge 11.6); porches attached to wing fronts with massive stone columns + arched openings; stone foundations per wing; storey-divide band; chimneys trim. Caveat: angled plan not modelled in single UV frame. Accent is now dark glass [0.10, 0.14, 0.18] for all panes; regular narrower window panes. Regression vs stage-3: no detached/floating elements added; defining features attached to modelled walls; identity/footprint flags unchanged.

## Judge reviews

# Judge review — 79000416 Riordan Estate (Coconino County, Arizona)

Separate critical judge (never sculptor), tranche az6-0. Evidence: nomination Section 7 text + photos from cache-az6-0 (labelled in critique where photos/text not digitized), candidate.gltf render via pipeline/render_gltf_png.py, README/sculpt.py palette (renderer ignores wall texture/tan shading, so materials judged from palette).

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: twin wings render as hip-roofed blocks; steep gables, angled plan and massive stone porch columns/arches not legible
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Complex of 2 contributing buildings, mansion modelled/gate house excluded, named polygon-overlap footprint. Dark log/shingle palette plausible, but log first floor vs shingle/plank second, stone foundations/porch arches and varied windows do not read; chimneys tiny. Windows sparse small slots.

## Regression / detail check
Perimeter foundation band detached-looking; window regularity too sparse/uniform for varied mansion openings; chimneys evidenced; no dormers/signage invented.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer, tranche az6-0)

Evidence: nomination Section 7 text + photos from cache-az6-0 (not-digitized labelled in critique), candidate.gltf render both views (front faces away in some), stage-3 render for regression, README palette (renderer tan/texture-blind, materials judged from palette/README). Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: twin wings still hip-roofed and parallel; documented angled plan and steep gables not legible, gate house excluded (complex)
footprintProblem: complex

### Critique
Stage-5 steepened wings, attached porches with massive stone columns/arched openings (legible opposite view), stone foundations, storey-divide band, trim chimneys. Log/shingle/stone palette documented. Wings read as parallel hip-roofed blocks, not angled steep-gabled wings from central core; windows sparse, a black door shard appears detached at centre opposite view.

### Regression / detail check
Porch attachment improved vs stage-3, but detached-looking door shard is a detail defect. Window rhythm sparse/varied as documented; chimneys evidenced; no invented dormers/signage.
