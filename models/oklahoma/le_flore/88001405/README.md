---
nrhp_ref: '88001405'
name: Shady Point School
state: oklahoma
county: le_flore
city: Shady Point
address: NE edge of the community
gers_id: f6fb25c2-0a12-4fda-9fb1-55ea4227ff4a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  reassignment
lon: -94.65964216
lat: 35.13240196
eave_height_m: 4.2
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001405
sculpt: sculpt.py
anchor:
  lon: -94.65964216
  lat: 35.13240196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f51c476238aa57c042d8dfc8f290414025e99ac937aa57c0f1d187d3ee904140974e907d35aa57c00e5bc4c1ef904140cc199b6736aa57c07655fbcff59041402bd4e47338aa57c05fffbffbf4904140909cf12238aa57c0b34b0ae2f2904140f51c476238aa57c042d8dfc8f2904140
  bbox:
  - -94.6596956
  - 35.1322884
  - -94.6595148
  - 35.1325016
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    reassignment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001405 — Shady Point School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1936 single-story rectangular 75x44ft cut/roughly coursed native sandstone, hipped roof, blind gable dormer above central front entry, front/side recessed archway entries, wood sash windows with cut stone sills reaching to eaves, two chimneys in photo.

## Match decision

Chosen GERS `f6fb25c2-0a12-4fda-9fb1-55ea4227ff4a` v4, score 5.6, dist 34.4 m,
area 266.3 m², sources ['Microsoft ML Buildings']. REJECTED nearest 78.5m2 at 21.3m (too small) and 1521.7m2 merged complex at 31m; chose idx2 score 5.6 dist 34.4m area 266.3m2 extents 21.1x13.1m vs nomination 22.9x13.4m size-convergence, identity_held.
Anchor = footprint ring vertex-mean (-94.65964216, 35.13240196), never the NRHP point
(-94.66006854299997, 35.13241887700008). Identity: identity_held size-convergence reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.1×13.1 m block on footprint axes
   (u at 104.0°, front at -v), roof form per evidence (hip).
2. Openings/features: bay rhythm (0 front / 4 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 4.2 m / total 6.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; dormer/gable window centred on front; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence reassignment") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001405 Shady Point School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1936 single-story rectangular 75x44ft cut/roughly coursed native sandstone, hipped roof, blind gable dormer above central front entry, front/side recessed archway entries, wood sash windows with cut stone sills reaching to eaves, two chimneys in photo. Model: 1. Massing: footprint-rooted 21.1×13.1 m block on footprint axes (u at 104.0°, front at -v), roof form per evidence (hip). 2. Openings/features: bay rhythm (0 front / 4 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in sculpt Match: score 5.6, dist 34.4 m, area 266.3 m², sources ['Microsoft ML Buildings']. REJECTED nearest 78.5m2 at 21.3m (too small) and 1521.7m2 merged complex at 31m; chose idx2 score 5.6 dist 34.4m area 266.3m2 extents 21.1x13.1m vs nomination 22.9x13.4m size-convergence, identity_held. Anchor = footprint rin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; dormer/gable window centred on front; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
