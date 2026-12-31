---
nrhp_ref: '82002355'
name: Casperson, W., House
state: delaware
county: new_castle
city: St. Georges
address: Kirkwood Rd.
gers_id: a31aed17-8e23-4b31-a810-e78b140e5279
overture_version: 2
status: finished
lon: -75.67389868000001
lat: 39.59041926
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002355
anchor:
  lon: -75.67389868000001
  lat: 39.59041926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000975643e21eeb52c073d6a71c93cb4340b43e40521feb52c0a811442795cb4340eda06d9024eb52c03e67c17a92cb4340d0b8702024eb52c0756c4e6f90cb4340975643e21eeb52c073d6a71c93cb4340
  bbox:
  - -75.6741067
  - 39.5903453
  - -75.67376
  - 39.5904893
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 82002355 — Casperson, W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

five-bay, two-and-a-half story, brick house center hall, low two-story wing with attached modern garage, both gable roofed composition shingles; two dormers each slope, front segmental arches/pilasters 6/6, rear gable dormers bargeboards; two interior end chimneys and walls stuccoed; small stuccoed chimney in service wing; five-bay hipped roof wooden porch on four Tuscan columns + two half-round, plain moulded doorway with fanlight; windows 6/6 plain surround lugsills; two 6/6 in each gable end (Text p.33). Photos p.1 front stucco/porch, wing left; p.3 rear enclosed porch, wing right. Dist 206.6m is to NRHP polygon point; polygon-overlap 1.00 + name-sim 0.88.

Identity confidence: confident — top candidate chosen (score 52.1, dist 206.6 m, area 211.9 m2, Overture name 'W. Casperson House', evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.88 'W. Casperson House'"], Overture height 4.6163482666015625). NRHP point [-75.67640984781457, 39.5908944014049] (never the anchor). Anchor = footprint ring vertex-mean (-75.67389868000001, 39.59041926), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.4 m. Main eave 6.0/ridge 9.0, wing eave 4.9/ridge 7.3, garage eave 3.0/ridge 4.6 from Photos pp.1,3; Overture height 4.62 m below main ridge, not used as total. Total 9.4 = chimney cap.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 82002355 Casperson House (NJ18, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/4.0/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Rear enclosed porch visible in Photo 3 is absent, replaced by regular rear windows.
footprintProblem: merged

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — Overture name 'W. Casperson House', polygon-overlap 1.00, name-sim 0.88 (206.6 m is to the NRHP polygon point, not a mismatch). Massing 4.0: five-bay 2.5-story main block, low two-story service wing, attached modern garage and hipped front porch in correct sequence/heights. Openings 4.0: five-bay facade with fanlight door, two dormers per slope, two attic windows in gable end, four-bay wing rhythm; rear enclosed-porch glazing missing and garage front is blank apart from its door. Features 3.5: porch columns, dormers, three stuccoed chimneys and steps present; dormers lack segmental-arch/pilaster and rear bargeboard detail, porch has five plain columns vs four Tuscan plus two half-round. Materials 4.0: WALL [0.90,0.87,0.80] stucco texture over brick, dark composition roof [0.35,0.33,0.32], pale trim — matches stuccoed walls/chimneys in text. Footprint 3.5: plain 211.9 m2 rectangle merging main block, wing and garage with inferred splits, and the front porch sits outside the footprint.
