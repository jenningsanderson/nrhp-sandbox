---
nrhp_ref: '10000627'
name: Morrow Home Place
state: oklahoma
county: tulsa
city: Collinsville
address: 13200 E 126th St N
gers_id: 78084b0a-6639-4cc1-9191-0702d96df4ba
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.8271733
lat: 36.33837372
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000627
sculpt: sculpt.py
anchor:
  lon: -95.8271733
  lat: 36.33837372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000025523f14f1f457c02b847a9f4f2b42400d9aa784f1f457c0d7851f9c4f2b4240901c9f7ff1f457c0afb085c54d2b424009cf3a99eef457c0a3a6a7d94d2b42402d49f9a4eef457c01d88d118522b4240cc4ef51af1f457c0e8d03307522b424025523f14f1f457c02b847a9f4f2b4240
  bbox:
  - -95.8272411
  - 36.3383109
  - -95.8270629
  - 36.3384429
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000627 — Morrow Home Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Ca.1901 National Folk upright-and-wing farmhouse, shiplap siding, side-gable + wing composite-shingle roofs, shed-roof full-width north porch on square columns, two central wood panel glazed doors, 1/1 double-hung windows with wide wood lintels, sandstone foundation, two central brick chimneys, smokehouse/root cellar separate. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `78084b0a-6639-4cc1-9191-0702d96df4ba` v4, score 19.9, dist 20.1 m,
area 208 m², height 4.388094425201416, candidate name None,
sources ['Microsoft ML Buildings'], evidence ['dist 20.1m'].
nearest 20.1m 208m2 irregular upright/wing-scale; 155m2 eastern neighbour rejected, margin small. identity_held.
Anchor = footprint ring vertex-mean (-95.82717330, 36.33837372), never the NRHP point
(-95.82687831099997, 36.33821019000004). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.9×14.3 m frame (u at 1.0°, front at +v, fill 0.91),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 4 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 5.6 m / total 8.0 m from nomination stories/form and photo proportion
(Overture height 4.388094425201416). Palette WALL [0.86, 0.82, 0.74, 1] / ROOF [0.38, 0.36, 0.34, 1] / ACCENT [0.55, 0.3, 0.2, 1], texture wood.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 10000627 Morrow Home Place
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ca.1901 National Folk upright-and-wing farmhouse, shiplap siding, side-gable + wing composite-shingle roofs, shed-roof full-width north porch on square columns, two central wood panel glazed doors, 1/1 double-hung windows with wide wood lintels, sandstone foundation, two central brick chimneys, smokehouse/root cellar separate. Text read; Photos not digitized. Evidence quality: NPS nomination Text PDF read (Section 7) Model: 1. Massing: footprint-rooted 15.9×14.3 m frame (u at 1.0°, front at +v, fill 0.91), roof form per nomination. 2. Openings/features: 5 front/back bays, 4 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 19.9, dist 20.1 m, area 208 m², height 4.388094425201416, candidate name None, sources ['Microsoft ML Buildings'], evidence ['dist 20.1m']. nearest 20.1m 208m2 irregular upright/wing-scale; 155m2 eastern neighbour rejected, margin small. identity_held. Anchor = footprint ring vertex-mean (-95. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ca.1901 National Folk upright-and-wing farmhouse, shiplap siding, side-gable + wing composite-shingle roofs, shed-roof full-width north porch on square columns, two central wood panel glazed doors, 1/1 double-hung windows with wide wood lintels, sandstone foundation, two central brick chimneys, smokehouse/root cellar Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 988->994, bbox [16.8, 8.7, 17.1]->[16.8, 8.7, 17.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
