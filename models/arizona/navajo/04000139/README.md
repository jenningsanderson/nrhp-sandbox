---
nrhp_ref: 04000139
name: Palmer, A.Z., House
state: arizona
county: navajo
city: Taylor
address: 26 E. Center
gers_id: 8f6dd571-f8ab-4def-8271-bfc5fa47eaca
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 8.0m
lon: -110.0899294
lat: 34.46534283
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000139
sculpt: sculpt.py
anchor:
  lon: -110.0899294
  lat: 34.46534283
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043f4b578c2855bc0f96a47718e3b4140bb8cac46c0855bc0d51e9b898e3b41403205c655c0855bc0df026443923b4140ba6ccf87c2855bc0970ee72b923b414043f4b578c2855bc0f96a47718e3b4140
  bbox:
  - -110.0899982
  - 34.4652845
  - -110.0898606
  - 34.4654011
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive nearest 8.0m
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000139 — Palmer, A.Z., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

One-story Folk Victorian, 40x45ft, stuccoed brick, sandstone foundation, gable-on-hip wood-shingle roof, gable dormers over centre entry + side porches (infilled c.1950), symmetrical 2/2 fenestration, fan/bull's-eye gable ornaments. Photo 1 viewed.

## Match decision

Chosen GERS `8f6dd571-f8ab-4def-8271-bfc5fa47eaca` v2, score 32.0, dist 8.0 m,
area 154.7 m², sources OpenStreetMap, Microsoft ML Buildings. score32.0 dist8.0m area154.7, nearest <=25m at Center/First corner, assumptive, margin 25.4; 12.8x12.5m fits 40x45ft.
Anchor = footprint ring vertex-mean (-110.0899294, 34.46534283), never the NRHP point
(-110.08978704899994, 34.46524810000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×12.5 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): centre entry dormer enlarged (2.4 m wide) and raised to the wall plane so it reads out of the hip, fan disc moved onto its gable front, side dormers enlarged, centre entry porch with deck/columns added, hip inset reduced. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 3.8 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 04000139 Palmer, A.Z., House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: centre-entry gable dormer/porch is buried in the oversized hip roof and the fan ornament sits as a disc on the roof slope
footprintProblem: none

## Critique
One-story stuccoed-brick square block, symmetrical fenestration, three gable dormers and trim band broadly match the 40x45 ft Folk Victorian description. However gable-on-hip character is weak: dormers are small/buried, recessed entry and side porches (infilled) are not readable, and the bull's-eye/fan disc is misplaced on the slope. Footprint fits dims, assumptive nearest at the corner.

## Regression / detail check
Windows regular and symmetrical; silhouette hip too dominant, dormers underscaled; ornament misplaced.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: infilled side porches still not readable and centre dormer/fan, though enlarged and on wall plane, remain small against the hip roof
footprintProblem: none

### Critique
One-story stuccoed-brick square block, symmetrical fenestration, three gable dormers, entry porch and fan now broadly match Folk Victorian evidence.

### Regression / detail check
No regression; fan disc moved off roof slope onto dormer front, window rhythm regular, dormers present, no signage expected.
