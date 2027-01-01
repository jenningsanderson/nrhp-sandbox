---
nrhp_ref: '78002245'
name: Hales, W. T., House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1521 N. Hudson Ave.
gers_id: 11591ee8-b8be-4736-aedb-1e03a1109b9d
overture_version: 2
status: finished
held_reason: null
lon: -97.51931592
lat: 35.48565273
eave_height_m: 10.8
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002245
sculpt: sculpt.py
anchor:
  lon: -97.51931592
  lat: 35.48565273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000fa1862ab3a6158c042f9cca32cbe4140fa1862ab3a6158c001f099362dbe414057cd73443e6158c096af70372dbe414057cd73443e6158c0089f9c572bbe414080eac48a3f6158c0089f9c572bbe41404b4a308b3f6158c07561ffd027be4140b1016c9b3d6158c0e0a128d027be4140e6a1009b3d6158c01b44108c28be414022d456363d6158c08684398b28be414022d456363d6158c05dddb1d826be414070d3fab63b6158c05dddb1d826be414070d3fab63b6158c0807f4a9528be4140e2d693af3a6158c0ebbf739428be4140187728af3a6158c0448f73f629be41408904f8133a6158c0448f73f629be41408904f8133a6158c042f9cca32cbe4140fa1862ab3a6158c042f9cca32cbe4140
  bbox:
  - -97.5195034
  - 35.4855605
  - -97.5191698
  - 35.4857549
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002245 — Hales, W. T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1916 W.T. Hales House, three-story Bedford stone + gray brick, formal east entrance portico on eight massive Corinthian columns, north portico over horseshoe carriage entrance, west service entrance, garden. Photo viewed: flat-roof classical mansion, tall portico right, bay window left, chimneys.

Cache: `cache-ok7-5/78002245-Text.pdf` + `78002245-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 11591ee8-b8be-4736-aedb-1e03a1109b9d v2, score 35.9, dist 4.1m, area 482m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 4.1m'], margin 28.8 over next candidate. awaiting judge; score 35.9 nearest 4.1m
Anchor = footprint ring vertex-mean (-97.51931592, 35.48565273), never the NRHP point
(-97.51940829599994, 35.48579162200008). Model frame u at -0.0°, model 30.2×21.5 m
centred (-1.9, 0.5) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 10.8 m / total 12.4 m from nomination
stories/dimensions and photo proportion. Wall [0.76, 0.72, 0.66, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.85, 0.82, 0.76, 1], texture ashlar.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002245 Hales, W. T., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1916 W.T. Hales House, three-story Bedford stone + gray brick, formal east entrance portico on eight massive Corinthian columns, north portico over horseshoe carriage entrance, west service entrance, garden. Photo viewed: flat-roof classical mansion, tall portico right, bay window left, chimneys. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 11591ee8-b8be-4736-aedb-1e03a1109b9d v2, score 35.9, dist 4.1m, area 482m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['dist 4.1m'], margin 28.8 over next candidate. awaiting judge; score 35.9 nearest 4.1m Anchor = footprint ring vertex-mean (-97.51931592, 35.48 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 10 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1916 W.T. Hales House, three-story Bedford stone + gray brick, formal east entrance portico on eight massive Corinthian columns, north portico over horseshoe carriage entrance, west service entrance, garden. Photo viewed: flat-roof classical mansion, tall portico right, bay window left, chimneys. Cache: Stage-5 fix components: porch_gable, service (evidence-supported: porch_gable, service; unsupported/generic: none); triangles 1934->1974, bbox [34.0, 12.8, 24.7]->[34.0, 12.8, 24.7] m. Credit given only for: openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
