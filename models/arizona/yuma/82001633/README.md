---
nrhp_ref: '82001633'
name: Fourth Avenue Junior High School
state: arizona
county: yuma
city: Yuma
address: 450 S. 4th Ave.
gers_id: da364ff6-2153-467b-b6a3-597778273535
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.6252126
lat: 32.71882117
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001633
sculpt: sculpt.py
anchor:
  lon: -114.6252126
  lat: 32.71882117
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ac4088bf01a85cc037b2e19f085c40401781b1be01a85cc024c5b6fb0b5c4040b07b86cb05a85cc0e2033bfe0b5c40400f9bc8cc05a85cc06798da52075c404086274fb406a85cc0fc57b153075c40404466d3b606a85cc0495c1146fd5b404050453bb805a85cc0b49c3a45fd5b4040b0647db905a85cc033880fecf85b4040412e71e401a85cc075498be9f85b4040ac6e9ae301a85cc0cd1253d8fb5b40401d10d72002a85cc0cd1253d8fb5b40408850002002a85cc0e2b8420e005c404035f680d401a85cc0e2b8420e005c4040d5d63ed301a85cc0ecb078a0045c40405eba490c02a85cc081704fa1045c4040ff9a070b02a85cc037b2e19f085c4040ac4088bf01a85cc037b2e19f085c4040
  bbox:
  - -114.6254098
  - 32.7185337
  - -114.6251065
  - 32.719116
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001633 — Fourth Avenue Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front facade from east)

1920 three-story brick Neo-Classical Revival grammar/junior high school, roughly rectangular 215 ft wide x 85 ft deep, symmetrical transverse axis, projecting frontispiece flanked by long wings, six two-story Ionic columns portico supporting entablature continuing around entire structure, main entry second story reached by broad stairway, windows grouped in large rectangular openings. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `da364ff6-2153-467b-b6a3-597778273535` v2, score 37.1, dist 2.9 m,
area 1591.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 37.1, dist 2.9 m, area 1591 m2, footprint 28.4x64.4 m vs documented 25.9x65.5 m: strong dimension convergence, front east to 4th Ave. Identity probable. Overture height 20.6 m rejected as erroneous. Margin vs next candidate score: 36.2.
Anchor = footprint ring vertex-mean (-114.62521260, 32.71882117), never the NRHP point
(-114.62509877299999, 32.71871574200003).

## Model / stages / palette / heights

1. Massing: modelled walls u -13.0..8.0 m (east), v -31.5..31.5 m (north) about the
   anchor, front east; long three-story wings, projecting frontispiece, six-column Ionic portico, entablature band, broad entry stair.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): six two-story Ionic portico columns enlarged and moved clear of the frontispiece with full entablature/deck slabs and broad stair; grouped wing windows rebuilt as regular pairs, wing end-wall windows added, brick colour deepened and written as baseColorFactor. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 11.0 m / total 12.2 m: Three story + entablature from sheet/photo; Overture height 20.6 m rejected.
Palette WALL [0.54, 0.3, 0.21, 1], ROOF [0.42, 0.4, 0.38, 1], ACCENT [0.24, 0.26, 0.29, 1], texture brick,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001633 (independent, az2-2 Yuma)

Scores: 2/2/1/3/4 = 2.4
Verdict: HELD
Largest discrepancy: Six two-story Ionic portico columns, projecting frontispiece and continuous entablature are essentially missing; model reads as a long pitched-roof slab.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001633-Text.txt / img/82001633-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001633.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Footprint dimensions converge strongly (28.4x64.4 m vs 85x215 ft) and broad stair is present, but grouped large windows are concentrated on the end, long wings are blank, brick renders washed tan, and roof/entablature silhouette is wrong. Detail check fails on portico columns/entablature, the building's identity.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Pitched dark roof slab and fragmented entablature still contradict the documented continuous entablature/flat parapet silhouette, despite the restored portico.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001633-Text.txt / img/82001633-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Six portico columns with entablature/deck and broad stair now read, grouped wing windows and end-wall windows are present, brick is deepened, and footprint convergence (28.4x64.4 m vs 85x215 ft) is strong. Columns are thin, grouped windows render as bowtie/triangles, and long wings remain repetitive rather than large grouped openings.
Regression check: Portico/entablature restoration is documented identity, not added complexity; no signage/statue issue. Panelization bowties regress window regularity vs stage-3 even as count improved.
