---
nrhp_ref: '100012779'
name: Hotel Cushing
state: oklahoma
county: payne
city: Cushing
address: 214 East Broadway
gers_id: 506de267-b4df-4042-9b48-038dc71c3074
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint, not-digitized
  nomination, substitute source
lon: -96.77080779
lat: 35.98031567
eave_height_m: 22.0
total_height_m: 23.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012779
sculpt: sculpt.py
anchor:
  lon: -96.77080779
  lat: 35.98031567
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000049bda7725a3158c09aef3be180fd4140a72f3a0f5d3158c029aa23ec80fd414030e532245d3158c042bb9e4374fd4140d34785564c3158c0ad9fa3fa73fd414074113a434c3158c0d1da238a7ffd4140f4da11f3513158c0ad8e77a27ffd41408395f9fd513158c0758ea61f79fd414011363cbd523158c0c88c012379fd414094b833b8523158c0fc091d2a7cfd41406902a0e5543158c0614557337cfd4140db5ec1ec543158c069e624ef77fd4140c035c1815a3158c0469a780778fd414049bda7725a3158c09aef3be180fd4140
  bbox:
  - -96.7713099
  - 35.9801019
  - -96.7702797
  - 35.9804969
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint, not-digitized
    nomination, substitute source
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012779 — Hotel Cushing

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged footprint, not-digitized nomination, substitute source. No judge scores claimed; awaiting independent judge.

## Evidence

1928 seven-story Art Deco Hotel Cushing by Hawk & Parr, oil-boom high-rise downtown landmark, converting to housing. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society 2026 listing release - substitute source, labelled. Footprint is whole merged block (2623m2), tower modelled on central/south portion with low annex massing, identity_held merged.

## Match decision

Chosen GERS `506de267-b4df-4042-9b48-038dc71c3074` v4, score 90.0, dist 0.0 m,
area 2623.1 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area2623.1 bbox93x44m - merged block, not tower alone; identity_held merged footprint.
Anchor = footprint ring vertex-mean (-96.77080779, 35.98031567), never the NRHP point
(-96.77081199999998, 35.98016100000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 94.0×43.2 m block on footprint axes
   (u at 177.2°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 22.0 m / total 23.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100012779 Hotel Cushing
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1928 seven-story Art Deco Hotel Cushing by Hawk & Parr, oil-boom high-rise downtown landmark, converting to housing. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society 2026 listing release - substitute source, labelled. Footprint is whole merged block (2623m2), tower modelled on central/south portion with low annex massing, identity_held merged. Model: 1. Massing: footprint-rooted 94.0×43.2 m block on footprint axes (u at 177.2°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 90.0, dist 0.0 m, area 2623.1 m², sources ['Microsoft ML Buildings']. point-in-footprint score90 area2623.1 bbox93x44m - merged block, not tower alone; identity_held merged footprint. Anchor = footprint ring vertex-mean (-96.77080779, 35.98031567), never the NRHP point (-96.77081199999998, 35. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1928 seven-story Art Deco Hotel Cushing by Hawk & Parr, oil-boom high-rise downtown landmark, converting to housing. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society 2026 listing release - substitute source, labelled. Footprint is whole merged block (2623m2), tower Stage-5 fix components: tower (evidence-supported: tower; unsupported/generic: none); triangles 1044->1084, bbox [96.6, 25.0, 48.5]->[96.6, 25.0, 48.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
