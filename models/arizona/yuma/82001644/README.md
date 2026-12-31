---
nrhp_ref: '82001644'
name: Mayhew, Carmelita, House
state: arizona
county: yuma
city: Yuma
address: 660 1st Ave.
gers_id: 117ea0c7-cace-4cc7-96c7-cbdf970287b2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62117141
lat: 32.71497373
eave_height_m: 3.3
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001644
sculpt: sculpt.py
anchor:
  lon: -114.62117141
  lat: 32.71497373
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000097ca36cbc0a75cc0bbe188ff855b4040d2979471c2a75cc0c1e677f5855b40408bba206cc2a75cc02eeb596b835b40401a02db1cc2a75cc0586a076d835b40408542041cc2a75cc0cf58ea0f835b4040d9b9c4ecc0a75cc00a157717835b404038d906eec0a75cc0ec57f091835b40402da4b217c0a75cc0fe94cf97835b404080a20d1bc0a75cc003c2983e855b404038abf4c9c0a75cc01b04673a855b404097ca36cbc0a75cc0bbe188ff855b4040
  bbox:
  - -114.6212429
  - 32.7149372
  - -114.6210994
  - 32.7150268
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001644 — Mayhew, Carmelita, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front facade from east)

1909 one-story adobe cottage, asymmetrical massing irregular plan about 35x40 ft, broad ridge roof main body, smaller gable roof over extension on front facade, small rectangular ventilators each gable, double-hung windows, main entry in recess beside central front room bay, front gable wall multi-paned diamond-shaped glass window, heavy vegetation obscures elevations in photo. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `117ea0c7-cace-4cc7-96c7-cbdf970287b2` v2, score 24.1, dist 15.9 m,
area 110.5 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate 15.9 m, score 24.1, area 110.5 m2, footprint 13.4x9.9 m vs documented 12.2x10.7 m: good dimension convergence, west side of 1st Ave front east. Assumptive nearest, identity held. Margin vs next candidate score: 4.9.
Anchor = footprint ring vertex-mean (-114.62117141, 32.71497373), never the NRHP point
(-114.62093042199996, 32.71500410500005).

## Model / stages / palette / heights

1. Massing: modelled walls u -6.7..6.7 m (east), v -4.0..5.9 m (north) about the
   anchor, front east; adobe block, broad main ridge, smaller front gable extension east, diamond-pane front window.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): diamond-paned front gable window modelled as a true diamond with mullion, recessed entry kept open with sidelight (invented porch columns/roof removed), unevidenced chimney removed. Assumptive match remains held; photo vegetation-obscured. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.3 m / total 5.4 m: One story + broad ridge/front gable from sheet/photo; Overture height 4.1 m below ridge.
Palette WALL [0.89, 0.85, 0.77, 1], ROOF [0.44, 0.4, 0.36, 1], ACCENT [0.27, 0.29, 0.31, 1], texture stucco,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001644 (independent, az2-2 Yuma)

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Assumptive nearest match (15.9 m) and the defining diamond-paned front gable window / recessed entry beside central bay are not legible.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001644-Text.txt / img/82001644-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001644.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Footprint dimensions converge reasonably and broad main ridge plus smaller front gable are attempted with plausible adobe palette, but front extension reads as a porch, rectangular gable ventilators are weak, openings twist, and chimney is unevidenced. Photo is vegetation-obscured, so inference should stay labelled. Detail: diamond pane is identity.

## Re-judge (stage-5, independent)

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Assumptive nearest match at 15.9 m remains identity-held, and the smaller front-gable extension roof is fragmented so the recessed entry beside the central bay reads weakly.
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001644-Text.txt / img/82001644-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Broad ridge main roof, smaller front gable, true diamond-paned gable window with mullion, recessed entry with sidelight and adobe palette now read against the vegetation-obscured photo; footprint dimensions converge reasonably. Rectangular gable ventilators are tiny and openings bowtie.
Regression check: Invented porch columns/roof and unevidenced chimney removed (good simplification, no complexity without evidence); diamond window is documented identity. Panelization bowties regress opening regularity vs stage-3.
