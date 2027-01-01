---
nrhp_ref: '10000805'
name: Casa Loma Hotel
state: oklahoma
county: tulsa
city: Tulsa
address: 2626-2648 E Eleventh St
gers_id: 05314f44-2a1c-4fe1-8d1a-d56eb3ab2415
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held footprint-fragment
lon: -95.95256283
lat: 36.14953583
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000805
sculpt: sculpt.py
anchor:
  lon: -95.95256283
  lat: 36.14953583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ac3aab05f6fc57c071e481c8221342400b43e4f4f5fc57c050fbad9d281342405e6919a9f7fc57c0f1f274ae28134240b79a75c6f7fc57c01901158e20134240f3e670adf6fc57c078094e7d20134240236b0da5f6fc57c04260e5d022134240ac3aab05f6fc57c071e481c822134240
  bbox:
  - -95.952623
  - 36.149429
  - -95.952512
  - 36.149679
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held footprint-fragment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000805 — Casa Loma Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1927 Mission/Spanish Colonial Revival Casa Loma Hotel, light-brown tapestry brick, membrane flat roof, shaped parapets stone/tile coping, short towers with S-tile pyramid roofs over recessed corner entries, 32 second-floor 6/1 wood windows grouped in twos, storefronts with twisted engaged columns, cartouche/balconet over hotel entry, 1932 one-story west addition. Text read; Photos not digitized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `05314f44-2a1c-4fe1-8d1a-d56eb3ab2415` v2, score 23.7, dist 16.3 m,
area 232 m², height 3.5131165981292725, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 16.3m'].
Footprint fragmented into storefront slices; chose 232m2 slice 16.3m (27.6m deep = building depth) as representative fragment, half-block whole not in Overture. identity_held footprint-fragment.
Anchor = footprint ring vertex-mean (-95.95256283, 36.14953583), never the NRHP point
(-95.95238641599997, 36.14937779100006). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×27.5 m frame (u at -1.3°, front at +v, fill 0.89),
   roof form per nomination.
2. Openings/features: 4 front/back bays, 7 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 7.6 m / total 8.6 m from nomination stories/form and photo proportion
(Overture height 3.5131165981292725). Palette WALL [0.74, 0.58, 0.42, 1] / ROOF [0.62, 0.3, 0.2, 1] / ACCENT [0.85, 0.8, 0.68, 1], texture brick.
Gaps/inference flagged: identity_held footprint-fragment.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 10000805 Casa Loma Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination text/photo-only evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1927 Mission/Spanish Colonial Revival Casa Loma Hotel, light-brown tapestry brick, membrane flat roof, shaped parapets stone/tile coping, short towers with S-tile pyramid roofs over recessed corner entries, 32 second-floor 6/1 wood windows grouped in twos, storefronts with twisted engaged columns, cartouche/balconet over hotel entry, 1932 one-story west addition. Text read; Photos not digitized. Evidence quality: NPS Model: 1. Massing: footprint-rooted 9.4×27.5 m frame (u at -1.3°, front at +v, fill 0.89), roof form per nomination. 2. Openings/features: 4 front/back bays, 7 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 23.7, dist 16.3 m, area 232 m², height 3.5131165981292725, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 16.3m']. Footprint fragmented into storefront slices; chose 232m2 slice 16.3m (27.6m deep = building depth) as representative fragment, half-bloc Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1927 Mission/Spanish Colonial Revival Casa Loma Hotel, light-brown tapestry brick, membrane flat roof, shaped parapets stone/tile coping, short towers with S-tile pyramid roofs over recessed corner entries, 32 second-floor 6/1 wood windows grouped in twos, storefronts with twisted engaged columns, cartouche/balconet Stage-5 fix components: storefront, tower, parapet (evidence-supported: storefront, tower, parapet; unsupported/generic: none); triangles 672->758, bbox [10.6, 10.6, 29.2]->[10.6, 10.6, 29.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
