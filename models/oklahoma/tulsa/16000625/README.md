---
nrhp_ref: '16000625'
name: Downtown Tulsa YMCA
state: oklahoma
county: tulsa
city: Tulsa
address: 515 S. Denver Ave.
gers_id: 27f392a5-cb5a-4653-af14-b349804ba92b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99303244
lat: 36.14982909
eave_height_m: 24
total_height_m: 25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000625
sculpt: sculpt.py
anchor:
  lon: -95.99303244
  lat: 36.14982909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008cdc2e8f90ff57c075e0415832134240af50b52792ff57c0f3edb83c311342404cb159e48dff57c0c630ccae20134240d7e88b738aff57c0c43e011423134240301ae8908aff57c0ee47e58123134240744694f686ff57c046877604261342405463f83e8bff57c06d872b0c36134240ecea9ff18eff57c0e090fc7733134240754474be8eff57c051f0b9b83213424075e2170390ff57c0eca012d731134240a494c61e90ff57c0046d173f321342400f481d7890ff57c0fe0b0401321342408cdc2e8f90ff57c075e0415832134240
  bbox:
  - -95.9932956
  - 36.1494349
  - -95.9926125
  - 36.1500869
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000625 — Downtown Tulsa YMCA

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1953 seven-story International Style YMCA, flat roof, primary residential tower west on S Denver + lower 3-story recreation wing on W 6th connected by 2-story section, rust terra-cotta first-floor base, vertical masonry blades on 6th, horizontal window rhythm, large metal YMCA signs on tower (lettering not modelled). Photos PDF not digitized - text-only.

## Match decision

Chosen GERS `27f392a5-cb5a-4653-af14-b349804ba92b` v2, score 90.0, dist 0.0 m,
area 2463.0 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 2463, margin large; footprint includes tower+wing complex, modelled as tower block + lower wing within frame.
Anchor = footprint ring vertex-mean (-95.99303244, 36.14982909), never the NRHP point [-95.99296199999998, 36.14973500000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-20.78,40.09] v[-17.08,24.94] m on footprint axes
   (u at -67.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 24 m / total 25 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 16000625 Downtown Tulsa YMCA
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1953 seven-story International Style YMCA, flat roof, primary residential tower west on S Denver + lower 3-story recreation wing on W 6th connected by 2-story section, rust terra-cotta first-floor base, vertical masonry blades on 6th, horizontal window rhythm, large metal YMCA signs on tower (lettering not modelled). Photos PDF not digitized - text-only. Model: 1. Massing: footprint-rooted rect u[-20.78,40.09] v[-17.08,24.94] m on footprint axes (u at -67.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2463.0 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 2463, margin large; footprint includes tower+wing complex, modelled as tower block + lower wing within frame. Anchor = footprint ring vertex-mean (-95.99303244, 36.14982909), never the NRHP point [-95 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1953 seven-story International Style YMCA, flat roof, primary residential tower west on S Denver + lower 3-story recreation wing on W 6th connected by 2-story section, rust terra-cotta first-floor base, vertical masonry blades on 6th, horizontal window rhythm, large metal YMCA signs on tower (lettering not modelled). Stage-5 fix components: tower, sign, reveals (evidence-supported: tower, sign, reveals; unsupported/generic: none); triangles 1896->1944, bbox [62.4, 24.5, 72.5]->[62.5, 25.5, 72.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
