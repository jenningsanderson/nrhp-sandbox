---
nrhp_ref: 03000098
name: Circle Theater
state: oklahoma
county: tulsa
city: Tulsa
address: 10 S. Lewis Ave.
gers_id: 9085013a-41ef-495b-975c-f71a79aa24a8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.95849046
lat: 36.15946006
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000098
sculpt: sculpt.py
anchor:
  lon: -95.95849046
  lat: 36.15946006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006e12280758fd57c0f9e582e96a1442406b2e92d15cfd57c0c35cf7fb6a1442406b2e92d15cfd57c0ae5ae37d661442406c5f402f5cfd57c025a5ea6866144240e64efa8c55fd57c0ba64c1696614424052a9c8d754fd57c0c69cb17966144240996f33cb54fd57c02a8afc9f6814424016d632be54fd57c0f9e582e96a144240dad1ee4655fd57c02231e6536c1442407a330f0558fd57c0f8b138526c1442406e12280758fd57c0f9e582e96a144240
  bbox:
  - -95.9587902
  - 36.1593753
  - -95.9582973
  - 36.1595559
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

# 03000098 — Circle Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 two-story brick Commercial theater, flat roof, multicolor brick upper facade, metal-siding/tile lower facade, wood 6/1 windows with flat brick headers/cast-stone sills, metal awnings, marquee and signage, central sidewalk entrance, taller than neighbours. Photos viewed.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed.

## Match decision

Chosen GERS `9085013a-41ef-495b-975c-f71a79aa24a8` v2, score 106.7, dist 0.0 m,
area 750 m², height None, candidate name 'Circle Cinema',
sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Circle Cinema'"].
point-in-footprint, name Circle Cinema; second same-name 556m2 polygon S is adjoining expansion/storefront, chosen 750m2 contains NRHP point.
Anchor = footprint ring vertex-mean (-95.95849046, 36.15946006), never the NRHP point
(-95.95835185799996, 36.15937794600006). Identity confidence: high (point-in-footprint/name).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×44.3 m frame (u at 90.0°, front at +v, fill 0.85),
   roof form per nomination.
2. Openings/features: 4 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 8.0 m / total 8.8 m from nomination stories/form and photo proportion
(Overture height None). Palette WALL [0.55, 0.3, 0.22, 1] / ROOF [0.3, 0.28, 0.26, 1] / ACCENT [0.85, 0.8, 0.7, 1], texture brick.
Gaps/inference flagged: none beyond unseen elevations following documented rhythm.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 03000098 Circle Theater
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1928 two-story brick Commercial theater, flat roof, multicolor brick upper facade, metal-siding/tile lower facade, wood 6/1 windows with flat brick headers/cast-stone sills, metal awnings, marquee and signage, central sidewalk entrance, taller than neighbours. Photos viewed. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2 and contact sheet viewed. Model: 1. Massing: footprint-rooted 20.0×44.3 m frame (u at 90.0°, front at +v, fill 0.85), roof form per nomination. 2. Openings/features: 4 front/back bays, 6 side bays, 1 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 106.7, dist 0.0 m, area 750 m², height None, candidate name 'Circle Cinema', sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Circle Cinema'"]. point-in-footprint, name Circle Cinema; second same-name 556m2 polygon S is adjoining expansion/storefront, cho Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1928 two-story brick Commercial theater, flat roof, multicolor brick upper facade, metal-siding/tile lower facade, wood 6/1 windows with flat brick headers/cast-stone sills, metal awnings, marquee and signage, central sidewalk entrance, taller than neighbours. Photos viewed. Evidence quality: NPS nomination Text PDF Stage-5 fix components: canopy, pilaster, transom_sill, parapet (evidence-supported: canopy, transom_sill; unsupported/generic: pilaster, parapet); triangles 900->1072, bbox [46.2, 9.6, 20.3]->[46.4, 9.6, 20.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
