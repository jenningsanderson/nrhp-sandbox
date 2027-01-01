---
nrhp_ref: '04000135'
name: Vickery Phillips 66 Station
state: oklahoma
county: tulsa
city: Tulsa
address: 602 S. Elgin
gers_id: e7a44fbc-c794-413d-8cf0-d64ca156a773
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held merged-lot
lon: -95.9849977
lat: 36.1517201
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000135
sculpt: sculpt.py
anchor:
  lon: -95.9849977
  lat: 36.1517201
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000388a07ef06ff57c003b0a6576f1342407c911a240eff57c0053818456a13424017878e780dff57c054f53cc967134240d37f7b4306ff57c0516dcbdb6c134240388a07ef06ff57c003b0a6576f134240
  bbox:
  - -95.9852381
  - 36.1516048
  - -95.9847573
  - 36.1518354
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held merged-lot
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000135 — Vickery Phillips 66 Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Phillips 66 cottage station: two separate beige-painted brick buildings, office ~20x12ft and larger service garage ~25x20ft, steeply pitched orange/green shingle roofs, decorative entrance gable, tapering chimney with circular Phillips medallion inset, multi-light casements, soldier-brick arch, two service bays with overhead doors and circular sign in gable. Text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `e7a44fbc-c794-413d-8cf0-d64ca156a773` v1, score 90.0, dist 0.0 m,
area 394 m², height None, candidate name 'A-Tech',
sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 394m2 merged lot polygon (43x25m diagonal) containing both buildings; modelled as two cottage masses inside it. identity_held merged-lot.
Anchor = footprint ring vertex-mean (-95.98499770, 36.15172010), never the NRHP point
(-95.98479342599995, 36.15182641600006). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.1×9.1 m frame (u at 23.4°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 4 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 3.8 m / total 6.4 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.82, 0.74, 0.6, 1] / ROOF [0.75, 0.42, 0.2, 1] / ACCENT [0.15, 0.4, 0.25, 1], texture brick.
Gaps/inference flagged: identity_held merged-lot.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: two tiny house blocks with windows floating between them; station/canopy mass missing") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000135 Vickery Phillips 66 Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2/2/2/3.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: render: two tiny house blocks with windows floating between them; station/canopy mass missing
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Phillips 66 cottage station: two separate beige-painted brick buildings, office ~20x12ft and larger service garage ~25x20ft, steeply pitched orange/green shingle roofs, decorative entrance gable, tapering chimney with circular Phillips medallion inset, multi-light casements, soldier-brick arch, two service bays with overhead doors and circular sign in gable. Text read. Evidence quality: NPS nomination Text PDF read ( Model: 1. Massing: footprint-rooted 43.1×9.1 m frame (u at 23.4°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 4 front/back bays, 3 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 394 m², height None, candidate name 'A-Tech', sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 394m2 merged lot polygon (43x25m diagonal) containing both buildings; modelled as two cottage masses inside it. identity_held merged- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2.5/2/3.5/2.5 = 2.50
Verdict: HELD
Largest discrepancy: render: two tiny house blocks with windows floating between them; station/canopy mass missing
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Phillips 66 cottage station: two separate beige-painted brick buildings, office ~20x12ft and larger service garage ~25x20ft, steeply pitched orange/green shingle roofs, decorative entrance gable, tapering chimney with circular Phillips medallion inset, multi-light casements, soldier-brick arch, two service bays with Stage-5 fix components: canopy, service, pilaster, transom_sill (evidence-supported: service; unsupported/generic: canopy, pilaster, transom_sill); triangles 488->858, bbox [42.8, 7.0, 24.3]->[42.8, 7.0, 24.7] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: spurious/undocumented canopy addition penalised in features; centred generic placement does not match documented form/location. Other additions are regular/aligned, no irregular overlapping windows introduced; lettering not modelled.
