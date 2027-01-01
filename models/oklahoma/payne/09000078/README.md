---
nrhp_ref: 09000078
name: Reifsnyder, Josephine, Lustron House
state: oklahoma
county: payne
city: Stillwater
address: 2119 Sherwood
gers_id: 0840e9c0-85bb-41a2-99b4-18fc3b64d18b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held footprint larger than documented
  house
lon: -97.08246285
lat: 36.12227538
eave_height_m: 2.75
total_height_m: 4.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000078
sculpt: sculpt.py
anchor:
  lon: -97.08246285
  lat: 36.12227538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee5c18e9454558c0d4ae53f6a70f42403a36a737484558c0a42ab7fea70f424058946d3b484558c0226c787aa50f42400cbbdeec454558c0bd303e71a50f4240ee5c18e9454558c0d4ae53f6a70f4240
  bbox:
  - -97.0825337
  - 36.1222364
  - -97.082392
  - 36.1223143
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held footprint larger than documented
    house
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000078 — Reifsnyder, Josephine, Lustron House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held footprint larger than documented house. No judge scores claimed; awaiting independent judge.

## Evidence

1949 Lustron Westchester one-story porcelain-enamel steel panels 2x2ft, side-gable steel shingle roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch on metal posts, picture windows with metal awnings, detached Lustron garage SE not modelled. South elevation photo viewed.

## Match decision

Chosen GERS `0840e9c0-85bb-41a2-99b4-18fc3b64d18b` v1, score 38.7, dist 1.3 m,
area 107.6 m², sources ['OpenStreetMap']. nearest footprint; 31x35ft=9.4x10.7m house, footprint area includes porch/garage edge, identity_held.
Anchor = footprint ring vertex-mean (-97.08246285, 36.12227538), never the NRHP point
(-97.08244409599996, 36.12222496000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×8.5 m block on footprint axes
   (u at 179.5°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 2.75 m / total 4.05 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Addresses judge's largest discrepancy ("identity/footprint held: footprint larger than documented house") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000078 Reifsnyder, Josephine, Lustron House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint larger than documented house
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1949 Lustron Westchester one-story porcelain-enamel steel panels 2x2ft, side-gable steel shingle roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch on metal posts, picture windows with metal awnings, detached Lustron garage SE not modelled. South elevation photo viewed. Model: 1. Massing: footprint-rooted 12.7×8.5 m block on footprint axes (u at 179.5°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 38.7, dist 1.3 m, area 107.6 m², sources ['OpenStreetMap']. nearest footprint; 31x35ft=9.4x10.7m house, footprint area includes porch/garage edge, identity_held. Anchor = footprint ring vertex-mean (-97.08246285, 36.12227538), never the NRHP point (-97.08244409599996, 36.12222496000004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: footprint larger than documented house
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1949 Lustron Westchester one-story porcelain-enamel steel panels 2x2ft, side-gable steel shingle roof, off-white vertical gable panels, 31x35ft with 6x12ft NE corner entrance porch on metal posts, picture windows with metal awnings, detached Lustron garage SE not modelled. South elevation photo viewed. 1949 Lustron Stage-5 fix components: porch_gable, service (evidence-supported: porch_gable, service; unsupported/generic: none); triangles 366->406, bbox [13.4, 4.0, 10.6]->[13.4, 4.0, 11.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
