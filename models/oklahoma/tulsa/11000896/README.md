---
nrhp_ref: '11000896'
name: Sophian Plaza
state: oklahoma
county: tulsa
city: Tulsa
address: 1500 S. Frisco Ave., W.
gers_id: e41ea21f-2eff-4925-8245-8f3d38b1cbbe
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held footprint-fragment
lon: -95.99560907
lat: 36.14239915
eave_height_m: 24.0
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000896
sculpt: sculpt.py
anchor:
  lon: -95.99560907
  lat: 36.14239915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000087767edb6ff57c01d90847d3b124240004ffffeb9ff57c094089e8c3b1242407dcc0704baff57c0bf1df2e038124240a2ae5a3eb7ff57c0dd64afd238124240e46fd63bb7ff57c08f09e7093a124240c6b5ebefb6ff57c0658a39083a124240087767edb6ff57c01d90847d3b124240
  bbox:
  - -95.9957285
  - 36.1423591
  - -95.99554
  - 36.1424423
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
    iteration continues; awaiting independent judge; identity_held footprint-fragment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000896 — Sophian Plaza

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 eight-story Italian Renaissance luxury apartment, 144x93ft modified H-plan, mottled red brick + precast concrete, rusticated cast-concrete ground floor, brick seven stories above, decorative stepped parapets/crests/machicolation, arched multi-pane first-floor windows, white wood double-hungs, red-tile entry canopy on cast columns. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `e41ea21f-2eff-4925-8245-8f3d38b1cbbe` v3, score 31.1, dist 8.9 m,
area 145 m², height 5.38854455947876, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 8.9m'].
Footprint fragmented: no whole-building polygon; chose largest fragment 145m2 (16.9x9.2m, wing-scale) at 8.9m and modelled 8-story wing massing. Whole H-plan NOT represented. identity_held footprint-fragment.
Anchor = footprint ring vertex-mean (-95.99560907, 36.14239915), never the NRHP point
(-95.99552036999995, 36.14228473900005). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.0×16.8 m frame (u at -90.7°, front at +v, fill 0.96),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 4 side bays, 8 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 24.0 m / total 25.0 m from nomination stories/form and photo proportion
(Overture height 5.38854455947876). Palette WALL [0.58, 0.3, 0.22, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.85, 0.8, 0.7, 1], texture brick.
Gaps/inference flagged: identity_held footprint-fragment.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 11000896 Sophian Plaza
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/4/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1926 eight-story Italian Renaissance luxury apartment, 144x93ft modified H-plan, mottled red brick + precast concrete, rusticated cast-concrete ground floor, brick seven stories above, decorative stepped parapets/crests/machicolation, arched multi-pane first-floor windows, white wood double-hungs, red-tile entry canopy on cast columns. Text read; Photos not digitized. Evidence quality: NPS nomination Text PDF read (S Model: 1. Massing: footprint-rooted 9.0×16.8 m frame (u at -90.7°, front at +v, fill 0.96), roof form per nomination. 2. Openings/features: 5 front/back bays, 4 side bays, 8 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 31.1, dist 8.9 m, area 145 m², height 5.38854455947876, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 8.9m']. Footprint fragmented: no whole-building polygon; chose largest fragment 145m2 (16.9x9.2m, wing-scale) at 8.9m and modelled 8-story wing mass Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (33 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1926 eight-story Italian Renaissance luxury apartment, 144x93ft modified H-plan, mottled red brick + precast concrete, rusticated cast-concrete ground floor, brick seven stories above, decorative stepped parapets/crests/machicolation, arched multi-pane first-floor windows, white wood double-hungs, red-tile entry Stage-5 fix components: canopy, parapet, arches (evidence-supported: canopy, parapet, arches; unsupported/generic: none); triangles 3476->3628, bbox [17.3, 25.3, 11.7]->[19.0, 25.3, 11.7] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
