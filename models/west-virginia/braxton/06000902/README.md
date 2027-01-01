---
nrhp_ref: 06000902
name: Smith, Michael, House
state: west-virginia
county: braxton
city: Cedarville
address: End of Cty Rte 5/11, 1 mi. from jct. Cty Rte. 19/26
gers_id: 30c6f281-188b-4e84-8411-8be4763341fc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.800981425
lat: 38.81095525
eave_height_m: 3.1
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000902
anchor:
  lon: -80.800981425
  lat: 38.81095525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000024e93f10453354c0671bc92fcd67434043f1193f433354c086263f98ca67434002f1ba7e413354c097299c93cd674340ae484c50433354c0781e262bd067434024e93f10453354c0671bc92fcd674340
  bbox:
  - -80.8010903
  - 38.8108702
  - -80.8008725
  - 38.8110403
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000902 — Smith, Michael, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

Double-pen log house 40x19 ft, 6-ft porch across entire front; original 22x19 ft 1848 hand-hewn logs on rock pillars, clay chinking, later lap siding; 1878 log addition 18x19 ft west end, double stone fireplace between sections; tin roof (orig oak shingle), attic loft. Photos PDF not digitized (22 KB placeholder) - text-only.

## Match decision

Top score 90 point-in-footprint, 177.9 m2, margin 68; 13.2x13.8 m frame vs 12.2x5.8 m house+porch: footprint oversize/square vs long rectangle, flagged provisional; modelled documented 40x19 ft plan centred in footprint.
Anchor = footprint ring vertex-mean (-80.800981425, 38.81095525),
never the NRHP point [-80.80098472399999, 38.81092683800006]. Footprint 177.9 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.1 m, total 5.6 m. Eave 3.1/total 5.6 from 1.5-story log house+attic; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 2.70, re-judge pending, status held): two pens differentiated at fireplace seam (1848 log pen with clay-chinking lines vs 1878 lap-sided addition, stepped eaves/ridges), porch floor, front steps, visible individual rock pillars under sills/porch, roof overhang reduced to 0.25 m, rear windows reduced to two inferred. Documented 40x19 ft plan not stretched to fill near-square oversize footprint; orientation/extent still unverified — footprint fit may stay <3. Text-only (photos not digitized).
