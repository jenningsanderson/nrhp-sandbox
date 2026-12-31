---
nrhp_ref: '83001337'
name: Lore, Charles B., Elementary School
state: delaware
county: new_castle
city: Wilmington
address: Fourth St. and Woodlawn Ave.
gers_id: e7b0cc1e-24de-43c6-b889-bc8d8a7d5d51
overture_version: 2
status: finished
lon: -75.57616022432433
lat: 39.75013357027027
eave_height_m: 9.0
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001337
anchor:
  lon: -75.57616022432433
  lat: 39.75013357027027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000d236fe44e5e452c03f28deb710e043408f7d7f39e9e452c01b1b704c05e043407e1efef5e5e452c0b747ca7102e04340791cab39e5e452c08ca83fb104e043404496bb85e4e452c034bf9a0304e0434091eee714e4e452c02781728005e043405501adafe4e452c0f7860cf505e043405cdb25bbe3e452c067c0b40309e04340b1e5f0a4e0e452c01ab9139106e0434057df0a72e1e452c075dc3a4904e04340e5f27a8be2e452c0456c0b2a05e04340333102cfe2e452c081423d7d04e0434038c02731e3e452c01b9139e004e043402c5789c3e3e452c087d79a5203e0434092da7a3ce3e452c0a5c233fc02e04340c7d3974ae4e452c0489858cfffdf4340b8c5a123dee452c0b58e05e0fadf4340a6e7829fdde452c0910e0f61fcdf4340f43faf2edde452c0aff9a70afcdf43405a226129dce452c04eb7ec10ffdf4340b3ddf3b2dce452c04e41237dffdf43404e469561dce452c02aadbf2500e04340f4b2dc88dde452c017b25f1c01e0434065129ac9dce452c0642fca2203e043408537b57dd9e452c0ca2ebda200e043400195e0c3dbe452c0f1643733fadf4340eb196778d8e452c081b5c590f7df4340462cbd91d4e452c04644317903e04340809a5ab6d6e452c0fda5a03605e04340a4422be6d6e452c057f1a19f04e04340d7e48464dce452c0a8dd544909e04340b33cb434dce452c078e3eebd09e043407763e6a7dde452c02a8826f50ae043409a0bb7d7dde452c084d3275e0ae043405c68f860e3e452c0bdf3d59f0ee04340dfa5d425e3e452c0c3b00d260fe04340d236fe44e5e452c03f28deb710e04340
  bbox:
  - -75.5767349
  - 39.7497426
  - -75.5754742
  - 39.7505102
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 83001337 — Lore, Charles B., Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

two and one-half story E-shaped red brick Flemish bond, Collegiate Gothic, steep slate gable roof, stone surrounds, battlements above entryways; northern front facade 4-story central tower flanked by two stories classrooms/offices, three classrooms per floor either side tower each band of six 9/9 windows; east/west wing street facades four classrooms per floor, east wing two stories, west three; center tower/auditorium/gymnasium behind tower flat roofs; stone water table; basket-arch doors, tower oriel 3-sided 4-window floors 2-3, 6/6 tower windows, three-step buttresses tower front corners, Seth Thomas clock 4th story, brick battlements stone coping; east wing center door/bay battlements/gable dormer/chimney; west wing flat facade two gable dormers; four brick diagonal triple-stack chimneys front roofline; office bay west of tower 7 windows battlements; 11-window copper bay east wall west wing (Text Sec.7 pp.1-2). Photo p.1 front/west wing. Footprint 3851m2 merged E-plan with courtyards; simplified to front range + side wings + flat-roof centre rear, courtyard notches retained.

Identity confidence: confident — top candidate chosen (score 53.7, dist 7.4 m, area 3851.0 m2, Overture name 'Charles B. Lore Elementary School', evidence ['dist 7.4m', "name-sim 0.84 'Charles B. Lore Elementary School'"], Overture height 10.103071212768555). NRHP point [-75.57626267799998, 39.750476425000045] (never the anchor). Anchor = footprint ring vertex-mean (-75.57616022432433, 39.75013357027027), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 9.0 m, total 16.8 m. Front/side eave 9.0/ridge 13.2, west wing eave 11.0, tower battlement 16.8 from Text (2.5 story + 4-story tower) and Photo p.1; Overture height 10.10 m near eave, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 83001337 Lore Elementary School (NJ18, separate critical judge, did not sculpt)

Final scores: 4.0/4.0/4.0/3.5/3.5 = 3.8
Verdict: PASS
Largest discrepancy: Office bay west of the tower (seven basket-arch windows, battlemented) is replaced by a standard six-window classroom band, and the copper growing-room bay is a dark solid block.
footprintProblem: merged

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — Overture name 'Charles B. Lore Elementary School', name-sim 0.84, 7.4 m, E-plan and tower converge. Massing 4.0: E-shaped 2.5-story front range, four-story central tower, two-story east and three-story west wings, flat-roof auditorium/gymnasium centre and courtyard notches retained. Openings 4.0: three classrooms per floor each side of tower as six-window bands, four-classroom side facades with correct floor counts, tower oriel windows and clock disc; office bay missing (see largest discrepancy) and rear windows inferred. Features 4.0: battlements/merlons, three-step tower buttresses, basket-arch doors, four diagonal triple-stack chimneys, east/west dormers, stone water table and growing-room bay all present; oriel is rectangular not three-sided and lettering not modelled. Materials 3.5: WALL [0.50,0.28,0.22] brick texture, slate roof [0.32,0.34,0.38] and pale stone trim match Collegiate Gothic description, but chimneys and copper bay use dark accent [0.16,0.20,0.28] instead of brick/copper. Footprint 3.5: 3851 m2 merged E-plan outline simplified to front range, side wings and centre block; extent and courtyards fit, internal splits inferred.
