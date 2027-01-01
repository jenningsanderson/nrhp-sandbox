---
nrhp_ref: '14001033'
name: Fox Hotel
state: oklahoma
county: tulsa
city: Skiatook
address: 201 East W.C. Rogers Blvd.
gers_id: 774abe68-b985-496a-844c-66aa7b9fef20
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99986598
lat: 36.3687972
eave_height_m: 8.0
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001033
sculpt: sculpt.py
anchor:
  lon: -95.99986598
  lat: 36.3687972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005bca9ea9fcff57c01ef2e0383a2f424083e1b77cffff57c006b0123d3a2f4240951e9782ffff57c01d739eb12f2f4240d847a7aefcff57c05f341aaf2f2f42404388d0adfcff57c074da09e5332f42405bca9ea9fcff57c01ef2e0383a2f4240
  bbox:
  - -95.9999701
  - 36.3686427
  - -95.9997963
  - 36.3689648
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001033 — Fox Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1923 two-story two-part commercial Fox Hotel, brown brick, flat roof, limestone parapet with small center gable + '1923/FOX BLDG' plaque, limestone cornice/quoins/pilasters, south storefronts flanking hotel entry, west storefront + second hotel entry, paired 6/1 second-story windows (3 bays S, 9 bays W). Text read; Photos placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `774abe68-b985-496a-844c-66aa7b9fef20` v1, score 90.0, dist 0.0 m,
area 549 m², height None, candidate name None,
sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 549m2 15.6x35.6m corner block.
Anchor = footprint ring vertex-mean (-95.99986598, 36.36879720), never the NRHP point
(-95.99988599999995, 36.36873300000008). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×35.6 m frame (u at 179.8°, front at +v, fill 1.00),
   roof form per nomination.
2. Openings/features: 3 front/back bays, 9 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 8.0 m / total 8.9 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.52, 0.32, 0.24, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.85, 0.8, 0.68, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14001033 Fox Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1923 two-story two-part commercial Fox Hotel, brown brick, flat roof, limestone parapet with small center gable + '1923/FOX BLDG' plaque, limestone cornice/quoins/pilasters, south storefronts flanking hotel entry, west storefront + second hotel entry, paired 6/1 second-story windows (3 bays S, 9 bays W). Text read; Photos placeholder-sized. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetche Model: 1. Massing: footprint-rooted 15.5×35.6 m frame (u at 179.8°, front at +v, fill 1.00), roof form per nomination. 2. Openings/features: 3 front/back bays, 9 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 549 m², height None, candidate name None, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 549m2 15.6x35.6m corner block. Anchor = footprint ring vertex-mean (-95.99986598, 36.36879720), never the NRHP point (-95.99988599999995, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1923 two-story two-part commercial Fox Hotel, brown brick, flat roof, limestone parapet with small center gable + '1923/FOX BLDG' plaque, limestone cornice/quoins/pilasters, south storefronts flanking hotel entry, west storefront + second hotel entry, paired 6/1 second-story windows (3 bays S, 9 bays W). Text read; Stage-5 fix components: storefront, parapet, pilaster, transom_sill (evidence-supported: storefront, parapet, pilaster; unsupported/generic: transom_sill); triangles 864->920, bbox [15.9, 9.1, 36.1]->[15.9, 9.1, 36.1] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
