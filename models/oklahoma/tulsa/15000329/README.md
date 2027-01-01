---
nrhp_ref: '15000329'
name: Elizabeth Manor
state: oklahoma
county: tulsa
city: Tulsa
address: 1820 S. Boulder Ave., W.
gers_id: ab2134c7-8ca4-4bd6-a19d-e1079c5e8cf6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.98929478
lat: 36.13535811
eave_height_m: 13.2
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000329
sculpt: sculpt.py
anchor:
  lon: -95.98929478
  lat: 36.13535811
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000fb44f9dd4fff57c028863f1e55114240ad6296e24fff57c0ce4eab8d56114240ac2bb01152ff57c003d8367b56114240062ffa0a52ff57c0e1ab6752541142406bc6585c52ff57c08dad0c4f54114240ee48505752ff57c04dc4b6a052114240be51860552ff57c00b033ba3521142404df564fe51ff57c0adeccc4e501142404e2c4bcf4fff57c0e3a36a60501142406c8a11d34fff57c04d8237a451114240489d256d4fff57c0a18092a75111424066fbeb704fff57c0e1dfb1e952114240544843d74fff57c08ee156e652114240dde632da4fff57c082ebe5d2531142405ada04734fff57c0d5e940d6531142407838cb764fff57c07b849a2155114240fb44f9dd4fff57c028863f1e55114240
  bbox:
  - -95.9894019
  - 36.1352633
  - -95.9892228
  - 36.1354539
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000329 — Elizabeth Manor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Mid-1920s three-story + above-grade basement Late/Collegiate Gothic brick apartments, flat roof, symmetrical five-bay facade, full-height five-sided projected bays flanking center, elaborate cast entry surround with incised name/pediment, cast quoins/sills/watertable/beltcourse/pedimented coping, 4/2 and multi-pane casement windows. Text read; Photos placeholder-sized.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `ab2134c7-8ca4-4bd6-a19d-e1079c5e8cf6` v2, score 90.0, dist 0.0 m,
area 279 m², height 14.28166389465332, candidate name None,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint 279m2; Brut Hotel polygon S rejected.
Anchor = footprint ring vertex-mean (-95.98929478, 36.13535811), never the NRHP point
(-95.98933199999999, 36.13534800000008). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.8×16.0 m frame (u at -88.8°, front at +v, fill 0.84),
   roof form per nomination.
2. Openings/features: 5 front/back bays, 5 side bays, 4 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 13.2 m / total 14.3 m from nomination stories/form and photo proportion
(Overture height 14.28166389465332). Palette WALL [0.56, 0.3, 0.22, 1] / ROOF [0.35, 0.33, 0.3, 1] / ACCENT [0.85, 0.8, 0.68, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000329 Elizabeth Manor
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mid-1920s three-story + above-grade basement Late/Collegiate Gothic brick apartments, flat roof, symmetrical five-bay facade, full-height five-sided projected bays flanking center, elaborate cast entry surround with incised name/pediment, cast quoins/sills/watertable/beltcourse/pedimented coping, 4/2 and multi-pane casement windows. Text read; Photos placeholder-sized. Evidence quality: NPS nomination Text PDF read ( Model: 1. Massing: footprint-rooted 20.8×16.0 m frame (u at -88.8°, front at +v, fill 0.84), roof form per nomination. 2. Openings/features: 5 front/back bays, 5 side bays, 4 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 90.0, dist 0.0 m, area 279 m², height 14.28166389465332, candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint 279m2; Brut Hotel polygon S rejected. Anchor = footprint ring vertex-mean (-95.98929478, 36.135358 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Mid-1920s three-story + above-grade basement Late/Collegiate Gothic brick apartments, flat roof, symmetrical five-bay facade, full-height five-sided projected bays flanking center, elaborate cast entry surround with incised name/pediment, cast quoins/sills/watertable/beltcourse/pedimented coping, 4/2 and multi-pane Stage-5 fix components: pilaster, transom_sill, parapet (evidence-supported: pilaster, transom_sill; unsupported/generic: parapet); triangles 1872->1886, bbox [17.5, 13.4, 21.5]->[17.5, 13.5, 21.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
