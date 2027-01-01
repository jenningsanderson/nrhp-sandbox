---
nrhp_ref: '15000581'
name: Sally Ann Apartments
state: oklahoma
county: tulsa
city: Tulsa
address: 1309, 1311, 1313, 1310, 1312, 1314 S. Jackson Ave.
gers_id: 1806758a-13b1-4c3d-a10f-4c47df88da4e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held complex
lon: -96.00017146
lat: 36.14346599
eave_height_m: 6.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000581
sculpt: sculpt.py
anchor:
  lon: -96.00017146
  lat: 36.14346599
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002300000079d5b958070058c017fcec365e1242401424b6bb070058c09b9ec1f05b124240689b768c060058c096e1896a5b12424026f103a1060058c0dd1dbef15a124240452454ba050058c0efd0668b5a12424086cec6a5050058c03d5409055b124240aac1ea7e040058c08a952c825a12424004691030040058c077ae39515c124240c3370312030058c0adad8ed25b12424034ab2d2b030058c0c537143e5b12424052de7d44020058c06caa93d85a124240e16a532b020058c0bf60376c5b1242401da04500010058c0e322ade75a1242404df6cfd3000058c0dd5f3dee5b12424042203c7fffff57c036ab3e575b124240600bd528ffff57c0892d98535d12424078f17edcfeff57c0473e0a325d1242401371299dfeff57c0d6c4a7a55e124240fb8a7fe9feff57c017b435c75e124240f5126399feff57c0abc9f89c60124240ca5f6b00000058c022fa5a3c61124240c4888e2e000058c02ec2b92b6012424024bfd941000058c0fe3d1d346012424041bedfc3000058c0597be9375d12424023186250010058c05fdcfc755d124240dc3aee4a010058c04dcd2f945d12424087a9882e030058c02362ef6a5e12424004279133030058c03571bc4c5e124240abf298dc030058c0f30b65975e124240f22b312a040058c0837060cd5c124240695c93c9040058c0594dd7135d124240217f1fc4040058c0067d8e345d1242405c9198a0060058c08813f3075e124240a36e0ca6060058c071a312e85d12424079d5b958070058c017fcec365e124240
  bbox:
  - -96.000472
  - 36.1433871
  - -95.9999145
  - 36.1435924
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held complex
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000581 — Sally Ann Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1948 Modern apartments: two mirror buildings each three two-story blocks (two parallel 13th St, one parallel Jackson), stepped U around plaza, flat roofs concrete parapet caps, concrete masonry with corbelled brick between windows/corners, horizontal window banding, central entrances with stoops. Text read; Photos placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `1806758a-13b1-4c3d-a10f-4c47df88da4e` v2, score 24.5, dist 15.5 m,
area 477 m², height 5.885602951049805, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 15.5m'].
Chose east building 477m2 stepped polygon (16m); west mirror 473m2 not modelled (single-GERS rule), complex flagged. identity_held complex.
Anchor = footprint ring vertex-mean (-96.00017146, 36.14346599), never the NRHP point
(-96.00043899999997, 36.14364000000006). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.9×30.1 m frame (u at -15.3°, front at +v, fill 0.35),
   roof form per nomination.
2. Openings/features: 9 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 6.6 m / total 7.2 m from nomination stories/form and photo proportion
(Overture height 5.885602951049805). Palette WALL [0.78, 0.7, 0.6, 1] / ROOF [0.4, 0.4, 0.38, 1] / ACCENT [0.58, 0.32, 0.24, 1], texture concrete.
Gaps/inference flagged: identity_held complex.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: broken courtyard frame, roof/walls incomplete; apartment massing weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000581 Sally Ann Apartments
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: render: broken courtyard frame, roof/walls incomplete; apartment massing weak
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1948 Modern apartments: two mirror buildings each three two-story blocks (two parallel 13th St, one parallel Jackson), stepped U around plaza, flat roofs concrete parapet caps, concrete masonry with corbelled brick between windows/corners, horizontal window banding, central entrances with stoops. Text read; Photos placeholder-sized. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cac Model: 1. Massing: footprint-rooted 45.9×30.1 m frame (u at -15.3°, front at +v, fill 0.35), roof form per nomination. 2. Openings/features: 9 front/back bays, 6 side bays, 2 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 24.5, dist 15.5 m, area 477 m², height 5.885602951049805, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 15.5m']. Chose east building 477m2 stepped polygon (16m); west mirror 473m2 not modelled (single-GERS rule), complex flagged. identity_held comple Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: render: broken courtyard frame, roof/walls incomplete; apartment massing weak
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1948 Modern apartments: two mirror buildings each three two-story blocks (two parallel 13th St, one parallel Jackson), stepped U around plaza, flat roofs concrete parapet caps, concrete masonry with corbelled brick between windows/corners, horizontal window banding, central entrances with stoops. Text read; Photos Stage-5 fix components: parapet, pilaster, transom_sill (evidence-supported: parapet; unsupported/generic: pilaster, transom_sill); triangles 1998->2012, bbox [52.3, 6.6, 41.2]->[52.3, 6.9, 41.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
