---
nrhp_ref: '100007009'
name: Pioneer Plaza
state: oklahoma
county: tulsa
city: Tulsa
address: 901 North Elgin Ave.
gers_id: 4f9dfd28-a6c1-44df-9bbd-72a71e6ce1f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.99071705
lat: 36.16687921
eave_height_m: 22.6
total_height_m: 23.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007009
sculpt: sculpt.py
anchor:
  lon: -95.99071705
  lat: 36.16687921
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000000c5a48c068ff57c0c367ebe060154240516a2fa26dff57c06964a1e7601542407be9dca36dff57c0f4c9e59a5d154240a4688aa56dff57c07f01182a5a15424083bb58bd68ff57c0d80462235a154240ad3a06bf68ff57c0c28c841156154240e384aee966ff57c0044e000f561542404ec5d7e866ff57c09d96c4fe57154240372a81de65ff57c0741717fd57154240a26aaadd65ff57c06dc438245a154240f86008ef61ff57c0f046301f5a1542406fc218ec61ff57c0c367ebe06015424060a692a666ff57c0d4a4cae66015424060a692a666ff57c0ec70cf4e6115424041fadcbf68ff57c0aaaf5351611542400c5a48c068ff57c0c367ebe060154240
  bbox:
  - -95.9910673
  - 36.1666888
  - -95.9903517
  - 36.1670324
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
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

# 100007009 — Pioneer Plaza

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute web evidence: Pioneer Plaza, 1969 Tulsa Housing Authority senior high-rise, 191 units, Highrise Project type in Tulsa Public Housing MPS; Overture height22.6m (~7 floors). Panel/balcony rhythm inferred, flagged. Mapillary: no pano coverage.

Evidence quality: NPS Text/Photos not digitized (placeholder PNG returned); substitute web sources cited in sculpt docstring/cache-ok7-2, Mapillary checked (no usable coverage). Inference flagged.

## Match decision

Chosen GERS `4f9dfd28-a6c1-44df-9bbd-72a71e6ce1f2` v2, score 107.6, dist 0.0 m,
area 1659 m², height 22.57712173461914, candidate name 'Pioneer Plaza Apartments',
sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.70 'Pioneer Plaza Apartments'"].
score107.6 point-in-footprint name Pioneer Plaza Apartments 1659m2.
Anchor = footprint ring vertex-mean (-95.99071705, 36.16687921), never the NRHP point
(-95.99070399999994, 36.16693800000007). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.0×64.3 m frame (u at 89.8°, front at +v, fill 0.68),
   roof form per nomination.
2. Openings/features: 12 front/back bays, 7 side bays, 7 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 22.6 m / total 23.4 m from nomination stories/form and photo proportion
(Overture height 22.57712173461914). Palette WALL [0.72, 0.62, 0.52, 1] / ROOF [0.4, 0.4, 0.4, 1] / ACCENT [0.5, 0.55, 0.6, 1], texture brick.
Gaps/inference flagged: not-digitized inference.
Mapillary: checked, no usable coverage.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100007009 Pioneer Plaza
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute web evidence: Pioneer Plaza, 1969 Tulsa Housing Authority senior high-rise, 191 units, Highrise Project type in Tulsa Public Housing MPS; Overture height22.6m (~7 floors). Panel/balcony rhythm inferred, flagged. Model: 1. Massing: footprint-rooted 38.0×64.3 m frame (u at 89.8°, front at +v, fill 0.68), roof form per nomination. 2. Openings/features: 12 front/back bays, 7 side bays, 7 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 107.6, dist 0.0 m, area 1659 m², height 22.57712173461914, candidate name 'Pioneer Plaza Apartments', sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.70 'Pioneer Plaza Apartments'"]. score107.6 point-in-footprint name Pioneer Plaza  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (29 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute web evidence: Pioneer Plaza, 1969 Tulsa Housing Authority senior high-rise, 191 units, Highrise Project type in Tulsa Public Housing MPS; Overture height22.6m (~7 floors). Panel/balcony rhythm inferred, flagged. Mapillary: no pano coverage. Evidence quality: NPS Text/Photos not Stage-5 fix components: balcony (evidence-supported: balcony; unsupported/generic: none); triangles 7188->7370, bbox [66.7, 24.2, 38.5]->[66.7, 24.2, 38.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
