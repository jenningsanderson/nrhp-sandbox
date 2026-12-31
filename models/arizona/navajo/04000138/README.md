---
nrhp_ref: 04000138
name: Standifird, Aquilla, House
state: arizona
county: navajo
city: Taylor
address: 306 S. Main St.
gers_id: 331fe7bb-4e73-4ad7-a256-f589510dbfb7
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive nearest 10.4m
lon: -110.09145247
lat: 34.4607016
eave_height_m: 5.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000138
sculpt: sculpt.py
anchor:
  lon: -110.09145247
  lat: 34.4607016
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000073b5ba41d9855bc033ca8ee8f93a41405a530f87db855bc05c1b2ac6f93a41405a3c0675db855bc0cf6cb2a1f63a41403efe1c30d9855bc0a51b17c4f63a414073b5ba41d9855bc033ca8ee8f93a4140
  bbox:
  - -110.0915239
  - 34.4606516
  - -110.0913811
  - 34.4607516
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
    iteration continues; identity assumptive nearest 10.4m
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000138 — Standifird, Aquilla, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

1.5-story Hall-and-Parlor red-sandstone farmhouse, L plan, side-gable over 2-story front, shed over rear ell, 1924 one-story shed/hip addition wrapping south+west, symmetrical facade 2/2 windows flanking central transomed door, gable-end windows, terraces. Photo 1 viewed.

## Match decision

Chosen GERS `331fe7bb-4e73-4ad7-a256-f589510dbfb7` v1, score 29.6, dist 10.4 m,
area 135.0 m², sources OpenStreetMap. score29.6 dist10.4m area135.0, nearest <=25m on Main St, assumptive, margin 13.3.
Anchor = footprint ring vertex-mean (-110.09145247, 34.4607016), never the NRHP point
(-110.09157972299994, 34.460572126000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×10.6 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): plan rebuilt as three legible volumes: 2-story side-gable front block, lower shed-roof rear ell east, and 1-story addition wrapping west+south; all openings on local volume walls. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 5.8 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 04000138 Standifird, Aquilla, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: L-shaped plan with side-gable front, shed-roof rear ell and wrapping 1924 addition is not legible — model reads as a plain block with a side strip and hip-like roof
footprintProblem: none

## Critique
Red sandstone, symmetrical door flanked by windows, gable-end upper windows and terrace are present in code, but the render's roof/massing does not show the hall-and-parlor front, broken shed ell, or south/west wrapping addition. Features beyond a band and terrace are missing. Footprint is assumptive nearest on Main St with plausible area.

## Regression / detail check
Windows regular; silhouette roof form ambiguous/wrong; no dormers/chimney modelled or clearly evidenced.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: three-volume L plan is legible but roof intersections (side-gable front, shed ell, wrapping 1924 addition) read messy/grey and openings are sparse
footprintProblem: none

### Critique
Red-sandstone front, symmetrical door/windows, lower ell and wrapping addition now distinguishable versus plain stage-3 block.

### Regression / detail check
No detached-opening regression; added roof complexity is evidence-based but silhouette junctions are incoherent, terraces/chimney detail limited.
