---
nrhp_ref: '79002007'
name: Magnolia Petroleum Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 722 N. Broadway St.
gers_id: 571b11b8-36ce-4ddf-89bc-09df8134b5cd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51382938
lat: 35.47480964
eave_height_m: 17.5
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002007
sculpt: sculpt.py
anchor:
  lon: -97.51382938
  lat: 35.47480964
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000004133e3c8de6058c010108244c9bc414060a692a6e66058c0d4dd2ba9c9bc41408a3c49bae66058c0e3cb9fcac4bc414081e8eedfe16058c0bf23cf9ac4bc4140ff8870ddde6058c0d1329c7cc4bc41404133e3c8de6058c010108244c9bc4140
  bbox:
  - -97.5140825
  - 35.4747463
  - -97.5135977
  - 35.4749042
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002007 — Magnolia Petroleum Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919 Magnolia Petroleum Building, five-story Sullivanesque reinforced concrete, blonde brick north/west, limestone projecting eave/cornice/arches, simulated torches, vertical windows, columns/pilasters, limestone/glass-block/metal-spandrel bands, embossed MAGNOLIA lettering (not modelled). Overture name 'Magnolia Building'.

Cache: `cache-ok7-5/79002007-Text.pdf` + `79002007-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS 571b11b8-36ce-4ddf-89bc-09df8134b5cd v1, score 109.3, dist 0.0m, area 709m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.77 'Magnolia Building'"], margin 81.2 over next candidate. awaiting judge
Anchor = footprint ring vertex-mean (-97.51382938, 35.47480964), never the NRHP point
(-97.51398768099995, 35.47486107900005). Model frame u at -1.7°, model 43.6×16.4 m
centred (-1.0, 1.5) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 17.5 m / total 18.6 m from nomination
stories/dimensions and photo proportion. Wall [0.74, 0.62, 0.46, 1], roof
[0.42, 0.4, 0.38, 1], accent [0.82, 0.78, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002007 Magnolia Petroleum Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1919 Magnolia Petroleum Building, five-story Sullivanesque reinforced concrete, blonde brick north/west, limestone projecting eave/cornice/arches, simulated torches, vertical windows, columns/pilasters, limestone/glass-block/metal-spandrel bands, embossed MAGNOLIA lettering (not modelled). Overture name 'Magnolia Building'. Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS 571b11b8-36ce-4ddf-89bc-09df8134b5cd v1, score 109.3, dist 0.0m, area 709m2, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.77 'Magnolia Building'"], margin 81.2 over next candidate. awaiting judge Anchor = footprint ring vertex-mean (-97.51382938, 35 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (1 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1919 Magnolia Petroleum Building, five-story Sullivanesque reinforced concrete, blonde brick north/west, limestone projecting eave/cornice/arches, simulated torches, vertical windows, columns/pilasters, limestone/glass-block/metal-spandrel bands, embossed MAGNOLIA lettering (not modelled). Overture name 'Magnolia Stage-5 fix components: pilaster, sign (evidence-supported: pilaster, sign; unsupported/generic: none); triangles 4128->4136, bbox [44.4, 17.6, 18.1]->[44.4, 17.6, 18.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
