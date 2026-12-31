---
nrhp_ref: '80000768'
name: Freeman, John A., House
state: arizona
county: navajo
city: Snowflake
address: Main and Freeman Sts.
gers_id: ff3ece0f-0cc7-4b2d-9f38-6b0d5339e4f0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.079278
lat: 34.5108771
eave_height_m: 6.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000768
sculpt: sculpt.py
anchor:
  lon: -110.079278
  lat: 34.5108771
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b53e9b0b12855bc009b254cd62414140d39c610f12855bc0f091280f66414140b46675bc13855bc07214200a664141409708afb813855bc08c344cc862414140b53e9b0b12855bc009b254cd62414140
  bbox:
  - -110.0793296
  - 34.5108271
  - -110.0792264
  - 34.5109271
publishable: false
footprint_problem: too-small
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
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000768 — Freeman, John A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

1.5-story brick house, T plan 33x54ft, steep cross-gable shingled roof, corbelled chimneys at gables, two flush gabled wall dormers on front, two-level full-width front porch (4 turned posts, spindlework, balustrade), transomed door flanked 2/2 windows, side/rear porches + 1-story hip addition. Photo E/S viewed.

## Match decision

Chosen GERS `ff3ece0f-0cc7-4b2d-9f38-6b0d5339e4f0` v2, score 90.0, dist 0.0 m,
area 103.1 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint area103.1 but 9.5x11.1m is smaller than 33x54ft T plan: footprint truncated to front block, rear wing not in footprint; modelled within footprint, too-small flagged.
Anchor = footprint ring vertex-mean (-110.079278, 34.5108771), never the NRHP point
(-110.07926953999998, 34.510844709000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.5×11.1 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): cross-gable T-plan modelled within the truncated footprint: front block (N-S ridge), intersecting E-W cross-gable rear wing and 1-story hip addition, chimneys at all three gable ends, flush east dormers, stouter porch posts with lower deck; rear wing beyond the footprint remains unmodelled (footprint too-small, as flagged). Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 6.0 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000768 Freeman, John A., House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint truncates the 33x54 ft T-plan to the front block and the steep cross-gable roof is modelled as a single gable
footprintProblem: too-small

## Critique
Brick 1.5-story house with two-level full-width front porch, balustrade, flush gabled dormers, transomed door flanked by windows and corbelled gable chimneys is recognisable from the front. But the T-plan rear wing, cross-gable intersections, side/rear porches and hip addition are absent because the 103.1 m2 footprint is far smaller than the nomination plan. Porch posts are very thin/scaffold-like in render.

## Regression / detail check
Windows regular; silhouette cross-gable missing; dormers/chimneys present and correctly placed.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint too-small/truncated: rear wing beyond footprint unmodelled, so full 33x54 ft T-plan and side/rear porches remain incomplete
footprintProblem: too-small

### Critique
Cross-gable intersecting wings, hip addition, three gable chimneys, flush dormers and two-level full-width porch now read from front.

### Regression / detail check
Cross-gable regression fixed, porch posts stouter; dormers/chimneys correct count/type, window rhythm regular, no added unevidenced complexity.
