---
nrhp_ref: '83002107'
name: Sherman Machine and Iron Works Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 26 E. Main St.
gers_id: ded5346e-f91b-4e12-a4ea-48d213dec39b
overture_version: 2
status: finished
held_reason: null
lon: -97.51100016
lat: 35.46738866
eave_height_m: 6
total_height_m: 7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002107
sculpt: sculpt.py
anchor:
  lon: -97.51100016
  lat: 35.46738866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a00c9fbeaf6058c099b44e01d5bb414089015cdaba6058c051a62c9ed5bb41402f151bf3ba6058c0e877abf8d0bb414047205ed7af6058c03086cd5bd0bb4140a00c9fbeaf6058c099b44e01d5bb4140
  bbox:
  - -97.5114105
  - 35.4672961
  - -97.5107266
  - 35.4674566
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 83002107 — Sherman Machine and Iron Works Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Sherman Machine: 1899 one-story foundry with exaggerated arched windows/doors, corbelled brick/limestone wedge arches on shared pilasters, Romanesque symmetry, plus 1928 two-story red-brick east section; north facade altered, brick added above roofline.

## Match decision

Chosen GERS `ded5346e-f91b-4e12-a4ea-48d213dec39b` v2, score 36.5, dist 3.5 m,
area 964.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.51100016, 35.46738866), never the NRHP point
(-97.51092756399999, 35.46747555300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 62.0×17.7 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 8 front bays, 3 side bays, 1 floor(s), arch openings, centred entry.
3. Refinement: documented features (eastblock); sign lettering not modelled.

Heights eave 6 m / total 7 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002107 Sherman Machine and Iron Works Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Sherman Machine: 1899 one-story foundry with exaggerated arched windows/doors, corbelled brick/limestone wedge arches on shared pilasters, Romanesque symmetry, plus 1928 two-story red-brick east section; north facade altered, brick added above roofline. Model: 1. Massing: footprint-rooted 62.0×17.7 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 8 front bays, 3 side bays, 1 floor(s), arch openings, centred entry. 3. Refinement: documented features (eastblock); sign lettering not modelled. Match: score 36.5, dist 3.5 m, area 964.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.51100016, 35.46738866), never the NRHP point (-97.51092756399999, 35.46747555300004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Sherman Machine: 1899 one-story foundry with exaggerated arched windows/doors, corbelled brick/limestone wedge arches on shared pilasters, Romanesque symmetry, plus 1928 two-story red-brick east section; north facade altered, brick added above Stage-5 fix components: arches, pilaster (evidence-supported: arches, pilaster; unsupported/generic: none); triangles 576->656, bbox [62.2, 9.9, 17.8]->[62.2, 9.9, 17.9] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
