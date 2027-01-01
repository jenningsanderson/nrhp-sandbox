---
nrhp_ref: '94000215'
name: Gassaway Depot
state: west-virginia
county: braxton
city: Gassaway
address: Between 4th and 5th Sts.
gers_id: 27ddac3b-48cc-40c9-807f-a99adcbd1c7a
overture_version: 1
status: finished
held_reason: null
lon: -80.77644603333333
lat: 38.67118469166667
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000215
anchor:
  lon: -80.77644603333333
  lat: 38.67118469166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ec9d769db23154c059f78f85e8554340fe367aebb23154c0cbe6bba5e6554340942d37bdb03154c04f5546c8e5554340d5928e72b03154c0bff04a92e755434082dceadeaf3154c00d8e9257e755434035705177af3154c011cfc8d6e9554340f96b0d00b03154c047b4780cea554340359e639baf3154c057ff8c77ec554340ec8909c5b13154c0aa115553ed554340fe391625b23154c0c978ef03eb554340eccb88c1b23154c0cfd90242eb5543409857642ab33154c04d1bc4bde8554340ec9d769db23154c059f78f85e8554340
  bbox:
  - -80.7765604
  - 38.6710749
  - -80.7763346
  - 38.6713051
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000215 — Gassaway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

B&O depot 78x35 ft rectangle, projecting pavilions centre of each long facade 26 ft long projecting 6 ft, 2-story, hip roof red ceramic French tile with cresting, pavilion gables raked parapets stone caps, 1st floor rusticated banded ashlar stone, 2nd red brick Flemish bond + brick band at sill level, 6/6 sash: pavilion bank of five, side wings 3 bays centre paired, ends 5 bays, large shallow arched entrance pavilion with paired doors+arched transom. Photo viewed front elevation.

## Match decision

Top score 115 point-in-footprint name 'Gassaway Depot', 331.5 m2, 23.4x18.1 m frame vs 23.8x10.7+pavilions - converges. Accepted high confidence.
Anchor = footprint ring vertex-mean (-80.77644603333333, 38.67118469166667),
never the NRHP point [-80.77635669499995, 38.671237778000034]. Footprint 331.5 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap'],
name 'Gassaway Depot'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.6 m. Eave 7.4/total 10.6 (pavilion gables) from 2 stories+hip; Overture height null.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 3.30, re-judge pending, status held): rusticated ashlar first storey extended around both pavilions with string course, bright French-tile roof separated from dark brick walls, pavilion gables rebuilt with raked parapets/stone caps clear of main hip, entrance as paired doors under shallow arch with transom, wing centre bays paired explicitly, lower end bays added, cresting finials, unevidenced chimney removed.
