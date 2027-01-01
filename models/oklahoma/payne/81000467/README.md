---
nrhp_ref: '81000467'
name: Citizens Bank Building
state: oklahoma
county: payne
city: Stillwater
address: 107 E. 9th St.
gers_id: fe38b873-ccc7-47e0-bc2c-d4c026818abb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint
lon: -97.05822142
lat: 36.11280432
eave_height_m: 5.6
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000467
sculpt: sculpt.py
anchor:
  lon: -97.05822142
  lat: 36.11280432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000093a3a597bd4358c0b37680cc730e42405eec0786bd4358c0392bfddf6c0e424073d13538b64358c0519bddff6c0e4240cceb8843b64358c09b34b2d0730e424093a3a597bd4358c0b37680cc730e4240
  bbox:
  - -97.0584468
  - 36.1126976
  - -97.0579968
  - 36.1129094
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000467 — Citizens Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged footprint. No judge scores claimed; awaiting independent judge.

## Evidence

Citizens Bank Building one-story red rock-faced sandstone, brick west party wall, south facade arcade of three round-headed openings (window-door-window) with colored-glass lunettes, limestone keystones, strong entablature/cornice, horizontal stone courses. Text read, photo viewed. Footprint merges bank with smaller buildings east.

## Match decision

Chosen GERS `fe38b873-ccc7-47e0-bc2c-d4c026818abb` v2, score 90.0, dist 0.0 m,
area 930.7 m², sources ['OpenStreetMap']. point-in score90 area930.7 40x23m merged block; bank modelled on west portion - identity_held merged.
Anchor = footprint ring vertex-mean (-97.05822142, 36.11280432), never the NRHP point
(-97.05823268399996, 36.11280326800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.4×23.4 m block on footprint axes
   (u at 180.1°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 5.6 m / total 6.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: merged footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 81000467 Citizens Bank Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Citizens Bank Building one-story red rock-faced sandstone, brick west party wall, south facade arcade of three round-headed openings (window-door-window) with colored-glass lunettes, limestone keystones, strong entablature/cornice, horizontal stone courses. Text read, photo viewed. Footprint merges bank with smaller buildings east. Model: 1. Massing: footprint-rooted 40.4×23.4 m block on footprint axes (u at 180.1°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 90.0, dist 0.0 m, area 930.7 m², sources ['OpenStreetMap']. point-in score90 area930.7 40x23m merged block; bank modelled on west portion - identity_held merged. Anchor = footprint ring vertex-mean (-97.05822142, 36.11280432), never the NRHP point (-97.05823268399996, 36.11280326800005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: merged footprint
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Citizens Bank Building one-story red rock-faced sandstone, brick west party wall, south facade arcade of three round-headed openings (window-door-window) with colored-glass lunettes, limestone keystones, strong entablature/cornice, horizontal stone courses. Text read, photo viewed. Footprint merges bank with smaller Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 432->438, bbox [40.7, 6.5, 23.9]->[40.7, 6.5, 23.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
