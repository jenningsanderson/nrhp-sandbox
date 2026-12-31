---
nrhp_ref: '82001645'
name: Methodist Episcopal Church
state: arizona
county: yuma
city: Yuma
address: 256 S. 1st Ave.
gers_id: c7f12717-d59d-4340-a6e1-64a9bdd9dec6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62116965
lat: 32.72239928
eave_height_m: 5.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001645
sculpt: sculpt.py
anchor:
  lon: -114.62116965
  lat: 32.72239928
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000068bc6367c0a75cc0339f18fe785c40409d84d217c2a75cc04be1e6f9785c4040de454e15c2a75cc076c8282a765c4040a97ddf64c0a75cc0f345312f765c404068bc6367c0a75cc0339f18fe785c4040
  bbox:
  - -114.6212215
  - 32.7223561
  - -114.6211178
  - 32.7224424
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001645 — Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front elevation from east)

1905 one-story Mission Revival church 35 ft wide x 50 ft deep, pitched roof concealed by curvilinear gable wall, string course top of facade, main entry through two-story bell tower southeast corner capped mission tile roof, round ventilator, arched doorways, Gothic window front facade, semi-circular element atop facade removed. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `c7f12717-d59d-4340-a6e1-64a9bdd9dec6` v2, score 39.0, dist 1.0 m,
area 91.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 39.0, dist 1.0 m, area 91.5 m2, footprint 9.7x9.5 m vs documented 10.7x15.2 m: front portion only, rear nave depth truncated/missing in Overture. Address sequence 248 parsonage/256 church/268 Brown supports assignment. Identity probable, footprint too-small. Margin vs next candidate score: 5.1.
Anchor = footprint ring vertex-mean (-114.62116965, 32.72239928), never the NRHP point
(-114.62110777499998, 32.722382278000055).

## Model / stages / palette / heights

1. Massing: modelled walls u -4.9..4.9 m (east), v -4.8..4.8 m (north) about the
   anchor, front east; mission gable front block, curvilinear parapet approx, SE bell tower tile cap, Gothic window, round vent.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): nave extended west to the documented 35x50 ft plan anchored at the front facade, curvilinear gable wall stepped in a curve concealing the pitched roof, Gothic window/round ventilator/string course enlarged, mission tile kept to the bell-tower cap only. Depth extension is inference; identity remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 5.2 m / total 9.0 m: One-story nave + two-story bell tower from sheet/photo; Overture height 6.5 m between nave/tower.
Palette WALL [0.91, 0.87, 0.79, 1], ROOF [0.62, 0.32, 0.24, 1], ACCENT [0.28, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001645 (independent, az2-2 Yuma)

Scores: 2/2/3/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Truncated front-only footprint omits rear nave depth of the documented 35x50 ft church, and curvilinear gable wall concealing the pitched roof is absent.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001645-Text.txt / img/82001645-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001645.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: SE bell tower with mission-tile cap and arched entry are recognisable, but dark pitched roof is exposed, string course/round ventilator/Gothic window are weak or twisted, and facade silhouette is straight-slab rather than curvilinear. Detail check fails on curvilinear parapet; removed semicircular element correctly not restored.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Truncated front-only footprint omits rear nave depth of the documented 35x50 ft church; extending the nave west anchored at the front facade is inference, so placement remains held.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001645-Text.txt / img/82001645-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: SE bell tower with mission-tile cap, arched entry, Gothic window, round ventilator and stepped curvilinear gable wall are now attempted and nave depth restored in form. Curvilinear silhouette is fragmented/stepped rather than smooth, string course is weak, dark pitched roof remains exposed behind the gable, and openings bowtie.
Regression check: Removed semicircular facade element correctly not restored and mission tile kept to the tower cap only; no invented signage. Panelization triangulation regresses facade cleanliness vs stage-3.
