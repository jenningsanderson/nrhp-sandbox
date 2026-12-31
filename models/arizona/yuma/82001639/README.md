---
nrhp_ref: '82001639'
name: Hotel del Ming
state: arizona
county: yuma
city: Yuma
address: 300 Gila St.
gers_id: dce91931-2b84-4490-a23e-3ee09923c07d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.61644257
lat: 32.72256853
eave_height_m: 9.8
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001639
sculpt: sculpt.py
anchor:
  lon: -114.61644257
  lat: 32.72256853
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000af3b82c06fa75cc0815f7e02835c40402e2a98e777a75cc01d160f94805c40403a1d6dc177a75cc0ba2efce07c5c40407566cc6e77a75cc0ae241ef57c5c4040bde71b2c77a75cc07a1dcc81795c40402fd7474c75a75cc074a213f8795c40407cfec57d75a75cc07396a3117d5c40407d0162b774a75cc025f95b4c7d5c4040716d4d5f74a75cc02100dd3c7a5c40403c77cc8a72a75cc098022db87a5c404042d8dfc872a75cc0d7b738cf7d5c404096c2cdf371a75cc04e5e64027e5c4040bac95ea571a75cc0569dd5027b5c40405c40c3f66ea75cc0c1c359b67b5c40408c097b246fa75cc05ed1521e825c4040af3b82c06fa75cc0815f7e02835c4040
  bbox:
  - -114.6166934
  - 32.7224581
  - -114.6161477
  - 32.7227481
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001639 — Hotel del Ming

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, north and east facades)

1926 three-story reinforced-concrete Spanish Colonial Revival hotel, about 160 ft wide x 70 ft deep x 35 ft high, rectangular first floor, upper two floors E-plan light wells between three residential wings, north/east facades rectangular and round-topped openings, short towers red-tiled hip roofs terminating main elevations. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `dce91931-2b84-4490-a23e-3ee09923c07d` v2, score 105.7, dist 0.0 m,
area 1106.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score 105.7 with name similarity Hotel Del Sol (Disused), area 1106.4 m2, footprint 51.1x32.1 m vs documented 48.8x21.3 m, south notches = E-plan light wells. Identity certain/probable. Margin vs next candidate score: 100.3.
Anchor = footprint ring vertex-mean (-114.61644257, 32.72256853), never the NRHP point
(-114.61630250999997, 32.722561443000075).

## Model / stages / palette / heights

1. Massing: modelled walls u -23.0..27.0 m (east), v -2.0..17.0 m (north) about the
   anchor, front north and east; three-story E-plan block, three south wings/light wells, red-tile hip towers terminating elevations, arched openings north/east.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): rectangular/round-topped opening rhythm added to south wing ends, light-well faces and west facade (north/east already modelled); terminating towers enlarged with red-tile hip caps and arched openings on three faces, main/wings roofs panelized dark flat roofs, unevidenced sign band removed. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 9.8 m / total 10.7 m: Documented 35 ft = 10.7 m total; eave 9.8 m below towers/parapet.
Palette WALL [0.89, 0.84, 0.74, 1], ROOF [0.62, 0.31, 0.23, 1], ACCENT [0.28, 0.3, 0.32, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001639 (independent, az2-2 Yuma)

Scores: 3/1/2/3/4 = 2.6
Verdict: HELD
Largest discrepancy: North/east facades are almost blank: the documented rectangular and round-topped opening rhythm of the three-story hotel is missing.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001639-Text.txt / img/82001639-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001639.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: E-plan/light-well massing and red-tile tower caps are recognisable and footprint/name convergence is strong, but wings are blank boxes, main roof is a cream slab, towers are undersized, and hotel signage/arched openings do not read. Detail: arched bay rhythm is identity; signage absence is secondary.

## Re-judge (stage-5, independent)

Final scores: 4/3/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: Documented north/east arched arcade rhythm (rectangular and round-topped openings, ground-floor arches) still does not read as the hotel's main elevations; visible wing openings are small repetitive bowties under a dark flat roof.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001639-Text.txt / img/82001639-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: E-plan light-well massing, three residential wings, terminating towers with red-tile hip caps and strong footprint/name convergence are recognisable, and opening rhythm was added to wing ends/light wells/west facade. Towers remain small, arched openings/signage do not read, and roof colour is darker than the B/W photo suggests.
Regression check: Unevidenced sign band removed (good, no invented signage); added openings are documented rhythm, but panelization bowties regress opening regularity vs stage-3.
