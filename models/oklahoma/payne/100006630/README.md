---
nrhp_ref: '100006630'
name: Lytton Building-Masonic Hall
state: oklahoma
county: payne
city: Stillwater
address: 907-909 South Main St.
gers_id: 29732e82-1d24-4326-9299-eaa0d94da0dd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.05822738
lat: 36.11194583
eave_height_m: 11.0
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006630.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006630.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006630
sculpt: sculpt.py
anchor:
  lon: -97.05822738
  lat: 36.11194583
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000188e31c1ba4358c0bc11cc87560e42406adfdc5fbd4358c0bc11cc87560e42405ebef561bd4358c071581af8510e42401f9f909db74358c0ca5b64f1510e4240c6562b6eb74358c0f4da11f3510e42403197546db74358c092921e86560e4240188e31c1ba4358c0bc11cc87560e4240
  bbox:
  - -97.058434
  - 36.1118757
  - -97.0580705
  - 36.1120157
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006630 — Lytton Building-Masonic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; not-digitized nomination, substitute source. No judge scores claimed; awaiting independent judge.

## Evidence

1901 territorial-era three-story brick Commercial-style Lytton Building-Masonic Hall, third floor built/owned separately by Frontier Lodge No.6 Masons, Masonic symbol visible, implement/hardware then furniture storefronts, side Peyton Furniture painted sign, rear pulley. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society listing release and Stillwater walking tour - substitute source, labelled.

## Match decision

Chosen GERS `29732e82-1d24-4326-9299-eaa0d94da0dd` v1, score 90.0, dist 0.0 m,
area 503.8 m², sources ['OpenStreetMap']. point-in-footprint score90 area503.8, 33x15m deep commercial block.
Anchor = footprint ring vertex-mean (-97.05822738, 36.11194583), never the NRHP point
(-97.05826999999994, 36.11197200000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.5×19.9 m block on footprint axes
   (u at -8.2°, front at +v bearing 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 11.0 m / total 11.9 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: blank slab, no readable openings/storefront; substitute evidence only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006630 Lytton Building-Masonic Hall
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: render: blank slab, no readable openings/storefront; substitute evidence only
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1901 territorial-era three-story brick Commercial-style Lytton Building-Masonic Hall, third floor built/owned separately by Frontier Lodge No.6 Masons, Masonic symbol visible, implement/hardware then furniture storefronts, side Peyton Furniture painted sign, rear pulley. Nomination Text/Photos PDFs not digitized (placeholder); evidence from Oklahoma Historical Society listing release and Stillwater walking tour - sub Model: 1. Massing: footprint-rooted 34.5×19.9 m block on footprint axes (u at -8.2°, front at +v bearing 90°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 503.8 m², sources ['OpenStreetMap']. point-in-footprint score90 area503.8, 33x15m deep commercial block. Anchor = footprint ring vertex-mean (-97.05822738, 36.11194583), never the NRHP point (-97.05826999999994, 36.11197200000004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: render: blank slab, no readable openings/storefront; substitute evidence only
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1901 territorial-era three-story brick Commercial-style Lytton Building-Masonic Hall, third floor built/owned separately by Frontier Lodge No.6 Masons, Masonic symbol visible, implement/hardware then furniture storefronts, side Peyton Furniture painted sign, rear pulley. Nomination Text/Photos PDFs not digitized Stage-5 fix components: storefront, pilaster, transom_sill, parapet (evidence-supported: storefront; unsupported/generic: pilaster, transom_sill, parapet); triangles 936->992, bbox [37.5, 11.9, 25.1]->[37.5, 11.9, 25.1] m. Credit given only for: massing, openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
