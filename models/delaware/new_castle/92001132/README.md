---
nrhp_ref: '92001132'
name: Green Meadow
state: delaware
county: new_castle
city: Odessa
address: Thomas Landing Rd. (DE 440), Appoquinimink Hundred
gers_id: 92ae04f0-ebb8-4d58-ae44-c20bb0225100
overture_version: 2
status: finished
lon: -75.61372639
lat: 39.448388030000004
eave_height_m: 6.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001132
anchor:
  lon: -75.61372639
  lat: 39.448388030000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000017ed968947e752c0fc17080264b9434081f6d9b749e752c05c68f86063b9434099f38c7d49e752c0a4d8767f61b94340eefd576746e752c0c866a26362b94340ee42739d46e752c01488e82164b943400c8dccc845e752c08529255f64b943405fd0420246e752c0d87d6c3766b9434029e8f69246e752c05bd2510e66b9434065e99ed046e752c01895d40968b94340f31318fc47e752c036806db367b9434017ed968947e752c0fc17080264b94340
  bbox:
  - -75.6138744
  - 39.4482879
  - -75.6136343
  - 39.4484875
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001132 — Green Meadow

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "two-story, five-bay brick dwelling approximately 50' x 19' with interior brick chimneys at both gable ends. A two-story, gable-roofed brick and frame wing 43' x 19' abuts the rear wall"
- "front (south) elevation is symmetrically fenestrated, with a five-bay arrangement including four windows and a centrally-placed door with a transom window"; "exterior is covered with stucco"; "projecting belt course that horizontally divides the first and second floors"; "cornice with its oversize dentils"
- Ell "equally divided by a central chimney into brick and frame sections. The brick section abuts the main block"
- Photos ph03 front: steep roof, three dormers, stucco; ph01 rear/east: frame ell section pale, screened porch, brick smokehouse east (merged in footprint east block, not modelled as separate building). Barn ph05 not modelled.

## Match decision

Top candidate chosen: exact Overture name 'Green Meadow', score 49.5, dist 15.5 m, area 206.8 m2. Footprint main + north ell matches text dims closely. East footprint block (u4.5..7.5) modelled as screened porch; contributing brick smokehouse east of house appears merged there and is not separately modelled. Identity confident.
Chosen GERS 92ae04f0-ebb8-4d58-ae44-c20bb0225100 v2, score 49.5, dist 15.5 m,
area 206.8 m2, Overture height 4.763640880584717, name 'Green Meadow',
evidence ['dist 15.5m', "name-sim 1.00 'Green Meadow'"]. NRHP point [-75.61351156599994, 39.448252377000074] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61372639, 39.448388030000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.0 m, total 10.0 m. Eave 6.0/ridge 9.4m steep roof + dormers ph03, chimneys 10.0. Overture height 4.76m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Smokehouse merged in footprint, unmodelled; dormers from photo only (not text); ell north openings inferred.

## Judge reviews

# Judge — 92001132 (separate critical judge NJ32, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: East footprint block modelled as open screened porch conflates the merged contributing brick smokehouse, which is not separately modelled.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity confident by exact Overture name 'Green Meadow'; main and ell dimensions closely match text 50x19 ft and 43x19 ft, steep roof with three south dormers, belt course, dentil band and three chimneys. Five-bay facade regular and correct; gable/ell fenestration somewhat over-regular/inferred. Palette stucco with pale frame ell section and dark asphalt roof is broadly right, though brick ell section is not distinguished and porch is unscreened. Footprint main+ell fit is good; merged smokehouse caps footprint at 3.0.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
