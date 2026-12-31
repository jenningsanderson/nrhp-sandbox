---
nrhp_ref: 84003236
name: Back River Farm
state: new-hampshire
county: strafford
city: Dover
address: Bay View Rd.
gers_id: cfd8c119-5391-49f0-b60f-cf6b8f21cdd9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (strafford-2): house-vs-barn unproven, 204m polygon-overlap
  only; verify chosen footprint is farmhouse (JUDGE)'
lon: -70.85575646666666
lat: 43.1407597
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003236.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003236.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003236
sculpt: sculpt.py
anchor:
  lon: -70.85575646666666
  lat: 43.1407597
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000725ead24c3b651c094cd0b660292454078bfc062c3b651c0e591e45e059245401ecd4708c5b651c05176e9150592454089247a19c5b651c03e4d77e805924540d0155bf7c5b651c080e0e0c1059245405f5d15a8c5b651c040457af601924540725ead24c3b651c094cd0b6602924540
  bbox:
  - -70.8558329
  - 43.1406849
  - -70.8556606
  - 43.1408053
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (strafford-2): house-vs-barn unproven,
    204m polygon-overlap only; verify chosen footprint is farmhouse (JUDGE)'
  sculptor_agent: b6d3818a-330b-4365-82fa-ddf33230c945
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003236 — Back River Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched (text+photos))

Samuel Emerson farmhouse: 5-bay central-chimney 2-story house, central double-door entrance, evenly spaced facade windows; east side 12/12 sash lengthened windows 2/floor + gable window, side entrance; west porch 1934; main block 40x35ft, 2-story shed-roofed rear ell offcenter NW, wood shingles over clapboard 1930s, rubble foundation, brick central chimney + modern ell chimney. Farm complex 4 contributing buildings; only farmhouse modelled.

## Match decision

All candidates 203-299m from NRHP point (farm centroid) BUT polygon-overlap 1.00 (inside NRHP farm polygon). Chosen cfd8c119 138m2 notched plan vs house 40x35ft=130m2+ell, height7.3m; rejected 71ebcd87 168m2 16.2x10.4m barn-like rectangle and b4f8a15d 23m2 shed. Assumptive identity_held: house-vs-barn not proven.
Anchor = footprint ring vertex-mean (-70.85575646666666, 43.1407597), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof/tower form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, finials/crosses as documented; lettering not modelled.

5. Fix round (judge HELD 3.20, house-vs-barn unproven): identity not settled in geometry; model made an exact nomination-dimension test - main block 40x35 ft (12.2x10.7 m) + off-centre rear shed ell (~140 m2 plan vs 138 m2 footprint), 5-bay facade with centre upper window, lengthened east sash + east side entrance, west porch rail. Identity remains flagged assumptive.

Heights eave 5.8 m / total 9.2 m (ridge 8.4, central chimney 9.15).
photo proportion. Gaps/inference flagged in match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 84003236 Back River Farm
Judge agent: separate judge
Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: House-vs-barn identity is unproven within farm polygon; verify chosen footprint is farmhouse before passing.
footprintProblem: unsure-match
Five-bay central-chimney farmhouse, rear shed ell, west porch and lengthened east windows match description if identity is right.
Facade rhythm is regular; central double door and gable window are placed well.
Wood-shingle palette and rubble foundation are plausible.
All candidates were 203-299 m from NRHP point; polygon overlap alone does not prove this is the house, so footprint fails.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: House-vs-barn identity within the farm polygon is still unproven; verify the chosen footprint is the farmhouse before passing.
footprintProblem: unsure-match
Exact 40x35 ft main block, off-centre rear shed ell, five-bay facade with centre upper window, lengthened east sash/side entrance, west porch and both chimneys match the nomination if identity is right.
Openings are regular with no stage-3 regression; wood-shingle/rubble palette remains only plausible.
Improvement vs prior 3.20, but footprint fit still fails the pass bar.
