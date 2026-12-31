---
nrhp_ref: '82001624'
name: Balsz House
state: arizona
county: yuma
city: Yuma
address: 475 2nd Ave.
gers_id: cc74f29c-fd43-42ec-95df-ceff5bfb2c00
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62234926
lat: 32.7189413
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001624
sculpt: sculpt.py
anchor:
  lon: -114.62234926
  lat: 32.7189413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000046b98f37d4a75cc06dcbdb6c075c40402889db57d4a75cc097a6adb6075c40407be35aa3d4a75cc00e959059075c404010e84cdad4a75cc0d8953bd8075c4040e64efa8cd5a75cc0f1c39cfb065c4040047fae6cd5a75cc05ca8a1b2065c4040816fe4cbd5a75cc0f7e2303d065c4040275591c0d5a75cc0f1af2f23065c4040d49b51f3d5a75cc0eb4e1ce5055c404064e94317d4a75cc0ca703c9f015c40400ba7165bd2a75cc0da5f2cc2035c4040a0072ddad2a75cc0c28defe6045c4040760f1a0bd4a75cc0cc2f39a4075c40400be6f91dd4a75cc0853bbc8c075c404046b98f37d4a75cc06dcbdb6c075c4040
  bbox:
  - -114.6224335
  - 32.7187995
  - -114.6222141
  - 32.7189894
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001624 — Balsz House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from northwest)

1899 one-story adobe/frame cottage, irregular plan, asymmetrical massing, intersecting gabled roofs (shingled), plastered walls, gable wall facing street with rectangular ventilator and casement door, second door in recessed facade adjoining, tall narrow discrete doors/windows, flat-roofed 1920s rear addition. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `cc74f29c-fd43-42ec-95df-ceff5bfb2c00` v1, score 38.8, dist 1.2 m,
area 225.9 m², sources OpenStreetMap.
Score 38.8, dist 1.2 m, area 225.9 m2, irregular 14-vertex outline fitting the irregular plan; footprint has a merged south-east tail, so the main intersecting-gable block is modelled on its north-west portion and the tail is not modelled. Identity probable, footprint merged. Margin vs next candidate score: 8.1.
Anchor = footprint ring vertex-mean (-114.62234926, 32.71894130), never the NRHP point
(-114.62237518299997, 32.718844423000064).

## Model / stages / palette / heights

1. Massing: modelled walls u -7.0..3.0 m (east), v -5.0..5.0 m (north) about the
   anchor, front west; intersecting gables: north block ridge east-west with street gable west, south wing ridge north-south, flat rear addition east.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): merged footprint's south-east tail now modelled as a low flat-roofed wing with openings; street-gable ventilator enlarged, tall narrow west window added, unevidenced chimney removed. Merged-footprint placement remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.4 m / total 5.6 m: One story + steep intersecting gables from sheet/photo proportion; no Overture height.
Palette WALL [0.88, 0.84, 0.76, 1], ROOF [0.42, 0.36, 0.32, 1], ACCENT [0.25, 0.28, 0.3, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001624 (independent, az2-2 Yuma)

Scores: 3/2/3/4/2 = 2.8
Verdict: HELD
Largest discrepancy: Merged 225.9 m2 footprint's south-east tail is unmodelled and the modelled subset is offset within it, so plan/placement do not match the irregular house as a whole.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001624-Text.txt / img/82001624-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001624.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Intersecting gables and flat rear addition are broadly right and plaster/shingle palette fits the B/W photo, but street-gable ventilator/casement door and recessed second door are not legible in the render, openings are sparse/twisted, and a chimney appears without nomination/photo evidence. Regression/detail: window regularity is not the issue; invented chimney and weak tall-narrow opening rhythm are.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Merged 225.9 m2 footprint placement remains unverified; modelling the south-east tail as a flat wing does not establish that the tail is part of the 1899 house rather than a merged neighbour/addition.
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001624-Text.txt / img/82001624-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Intersecting gables, plaster/shingle palette and flat rear/SE wings are broadly consistent with the sheet and B/W photo, and tall-narrow openings are now present. Street-gable ventilator/casement door and recessed second door still do not read clearly in the isometric render, roof planes overlap messily at the intersection, and several openings render as bowties.
Regression check: Stage-5 removed the unevidenced chimney (good, no silhouette regression) and added the SE tail/ventilator from evidence; panelization triangulation/bowtie openings are a render regression vs stage-3's cleaner planes, though opening count/regularity improved.
