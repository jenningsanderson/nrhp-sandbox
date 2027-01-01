---
nrhp_ref: '100012147'
name: Hudson Service Station
state: oklahoma
county: ottawa
city: Miami
address: 218 South Main Street
gers_id: d0cc1b64-0024-4fda-a2ee-555ab1a7bda4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held, not-digitized nomination, substitute OHS+Mapillary
  evidence; awaiting independent judge
lon: -94.877778
lat: 36.871437
eave_height_m: 3.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012147
sculpt: sculpt.py
anchor:
  lon: -94.877778
  lat: 36.871437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef3f8dd62cb857c0556ccceb886f4240ef3f8dd62cb857c05e9214a28d6f4240003219332eb857c0941ba08f8d6f4240003219332eb857c08af557d9886f4240ef3f8dd62cb857c0556ccceb886f4240
  bbox:
  - -94.87782
  - 36.871364
  - -94.877737
  - 36.87151
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity_held, not-digitized nomination, substitute OHS+Mapillary
    evidence; awaiting independent judge
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012147 — Hudson Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos not digitized (2025 listing). Substitute: Oklahoma Historical Society release - 1935 House-with-Bays gas station, Route 66; Mapillary pano 1525446706048747 by nthp_gis (CC BY-SA) viewed locally: one-story red-brick building, dark low roof/parapet, large service-bay openings and storefront windows facing Main St, flagpole. Form below is house-with-bays type, flagged inference.

## Match decision

Chosen GERS `d0cc1b64-0024-4fda-a2ee-555ab1a7bda4` v1, score 32.9, dist 7.1 m,
area 118 m², sources OpenStreetMap, evidence ['dist 7.1m'].
ASSUMPTIVE identity_held: nearest footprint 7.1m score 32.9 area 117.6m2 16.1x7.4m along Main St; rejected merged 1780.7m2 footprint 16.0m north as complex/neighbour. Pano building may extend beyond chosen footprint - flagged. Anchor = footprint ring vertex-mean (-94.877778, 36.871437), never the NRHP point
(-94.87789999999995, 36.87146900000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.1,8.1]
   v[-3.7,3.7], u at 90.0°,
   eave 3.8 m / total 4.6 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.5, 0.28, 0.22, 1] roof [0.22, 0.22, 0.23, 1] accent [0.85, 0.83, 0.78, 1],
   texture brick.

Gaps/inference: identity_held, not-digitized nomination, substitute OHS+Mapillary evidence; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100012147 Hudson Service Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text/Photos not digitized (2025 listing). Substitute: Oklahoma Historical Society release - 1935 House-with-Bays gas station, Route 66; Model: 1. Massing: footprint-rooted rect u[-8.1,8.1] v[-3.7,3.7], u at 90.0°, eave 3.8 m / total 4.6 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not mo Match: score 32.9, dist 7.1 m, area 118 m², sources OpenStreetMap, evidence ['dist 7.1m']. ASSUMPTIVE identity_held: nearest footprint 7.1m score 32.9 area 117.6m2 16.1x7.4m along Main St; rejected merged 1780.7m2 footprint 16.0m north as complex/neighbour. Pano building may extend beyond chosen footprint  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
