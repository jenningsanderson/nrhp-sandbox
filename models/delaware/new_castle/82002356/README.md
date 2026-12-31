---
nrhp_ref: '82002356'
name: Linden Hill
state: delaware
county: new_castle
city: St. Georges
address: US 13
gers_id: a3f74b7b-34fc-4b94-b7d9-eb45859e1ffa
overture_version: 2
status: finished
lon: -75.65528597272727
lat: 39.56343702727273
eave_height_m: 6.3
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002356
anchor:
  lon: -75.65528597272727
  lat: 39.56343702727273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002dedd45ceee952c07246de8321c84340e4373b08f0e952c030293e3e21c84340973ecffaefe952c049579f6120c843407fb4498ff0e952c09622f94a20c843407365506df0e952c08b941c661ec843401eba4505f3e952c0df0841fd1dc843406c578dcaf2e952c0e042c3071bc84340cc519154f0e952c0c2572a5e1bc843401a4bfd61f0e952c0ce5bd0d61cc843402d7aa702eee952c0b070372d1dc843402dedd45ceee952c07246de8321c84340
  bbox:
  - -75.6554578
  - 39.5633249
  - -75.655152
  - 39.5635228
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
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

# 82002356 — Linden Hill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

five-bay, two-and-one-half story brick house center hall, long kitchen wing at right angles; facade Flemish Bond, molded brick cornice, two interior end chimneys on gabled roof, third chimney center kitchen wing; three wooden dormers segmented arches/paneled pilasters; ground facade central doorway flanked by two windows, second floor five windows above; shutters (ground paneled); no windows north side, south two windows one each floor near right corner; three-bay one-story central porch turned columns, ogee arches (Text p.13). Photos p.1 east facade 3 dormers/metal roof/porch, p.3 south gable + kitchen wing west. NumCBldg 3: barn/shed/garage candidates rejected by name/class, main house only.

Identity confidence: confident — top candidate chosen (score 115.0, dist 0.0 m, area 305.6 m2, Overture name 'Linden Hill', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Linden Hill'"], Overture height 4.384902000427246). NRHP point [-75.65527075099999, 39.56344171500007] (never the anchor). Anchor = footprint ring vertex-mean (-75.65528597272727, 39.56343702727273), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 6.3 m, total 10.0 m. Main eave 6.3/ridge 9.6, kitchen wing eave 4.4/ridge 7.0 from Photos pp.1,3; Overture height 4.38 m below eave, not used. Total 10.0 = chimney.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 82002356 Linden Hill (NJ18, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Central porch is a narrow hipped cap on three columns, losing the wide three-bay ogee-arch porch in Photo 1.
footprintProblem: merged

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — point-in-footprint, Overture name 'Linden Hill', name-sim 1.00. Massing 4.0: five-bay 2.5-story main block with long kitchen wing at right angles, correct relative eaves/ridges and three facade dormers. Openings 4.0: facade ground door flanked by windows, five second-floor windows, dark upper and pale paneled ground shutters, two south-side windows and blank north side per text; kitchen-wing fenestration is a regular inferred rhythm. Features 3.5: dormers, turned porch columns, cornice band, three chimneys and steps present; ogee porch arches and dormer pilaster/rosette detail absent. Materials 3.5: WALL [0.52,0.30,0.24] brick texture and light metal roof [0.55,0.58,0.60] match Photos 1/3, but chimneys use near-black accent instead of brick and the molded brick cornice is pale trim. Footprint 3.5: 305.6 m2 outline merging main block and kitchen wing, porch deck outside footprint; splits inferred but extent fits.
