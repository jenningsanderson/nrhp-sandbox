---
nrhp_ref: '80004293'
name: Stillwater Santa Fe Depot
state: oklahoma
county: payne
city: Stillwater
address: 400 E. 10th St.
gers_id: b8e0f1ad-3b75-44c2-a379-eda249cc5bc6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held named candidate 168m, nearer
  rejected
lon: -97.05373592
lat: 36.11144538
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004293
sculpt: sculpt.py
anchor:
  lon: -97.05373592
  lat: 36.11144538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d839e72714358c0342b80ce490e4240cbbbea01734358c07cc91011480e42400ee896676f4358c08d3ff61f3e0e4240e65718c76d4358c07aa0ba5e3f0e42400d839e72714358c0342b80ce490e4240
  bbox:
  - -97.0538945
  - 36.1112709
  - -97.0535753
  - 36.1116274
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
    iteration continues; awaiting judge; identity_held named candidate 168m, nearer
    rejected
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004293 — Stillwater Santa Fe Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held named candidate 168m, nearer rejected. No judge scores claimed; awaiting independent judge.

## Evidence

Stillwater Santa Fe Depot two adjoining structures: 1915 red-brick depot approx 100x20ft green glazed terra-cotta shingle gable roof extended eave, arched openings east end, plus earlier frame depot three-gable wood-shingle roof two brick chimneys, bay/doors/windows trackside east, brick sidewalk/benches. Text read, photos viewed.

## Match decision

Chosen GERS `b8e0f1ad-3b75-44c2-a379-eda249cc5bc6` v1, score 25.0, dist 167.7 m,
area 401.1 m², sources ['OpenStreetMap']. named 'Stillwater Santa Fe Depot' candidate 401.3m2 at 167.7m; nearer Housing Authority footprints rejected wrong building - identity_held name convergence, NRHP point offset.
Anchor = footprint ring vertex-mean (-97.05373592, 36.11144538), never the NRHP point
(-97.05487615099997, 36.11286607000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.6×10.4 m block on footprint axes
   (u at -59.8°, front at +v bearing 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 4.4 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held: named candidate 168m, nearer rejected") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80004293 Stillwater Santa Fe Depot
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: named candidate 168m, nearer rejected
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Stillwater Santa Fe Depot two adjoining structures: 1915 red-brick depot approx 100x20ft green glazed terra-cotta shingle gable roof extended eave, arched openings east end, plus earlier frame depot three-gable wood-shingle roof two brick chimneys, bay/doors/windows trackside east, brick sidewalk/benches. Text read, photos viewed. Model: 1. Massing: footprint-rooted 40.6×10.4 m block on footprint axes (u at -59.8°, front at +v bearing 90°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 25.0, dist 167.7 m, area 401.1 m², sources ['OpenStreetMap']. named 'Stillwater Santa Fe Depot' candidate 401.3m2 at 167.7m; nearer Housing Authority footprints rejected wrong building - identity_held name convergence, NRHP point offset. Anchor = footprint ring vertex-mean (-97.05373592, 36.11 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: named candidate 168m, nearer rejected
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Stillwater Santa Fe Depot two adjoining structures: 1915 red-brick depot approx 100x20ft green glazed terra-cotta shingle gable roof extended eave, arched openings east end, plus earlier frame depot three-gable wood-shingle roof two brick chimneys, bay/doors/windows trackside east, brick sidewalk/benches. Text read, Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 952->1026, bbox [28.2, 7.6, 40.3]->[28.2, 7.6, 40.3] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
