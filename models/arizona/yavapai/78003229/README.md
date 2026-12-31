---
nrhp_ref: '78003229'
name: Fredericks House
state: arizona
county: yavapai
city: Prescott
address: 202 S. Pleasant
gers_id: d0bdcbc1-6d4e-4e83-a752-c419a61a639b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4649881
lat: 34.53963425
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003229
sculpt: sculpt.py
anchor:
  lon: -112.4649881
  lat: 34.53963425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009e17dd30c01d5cc0ba23ad4214454140c1ea234bc11d5cc0c056ae5c144541406decc847c11d5cc05ba5aabf1445414055e9dd0ec31d5cc06c109ce9144541406726bd14c31d5cc0d2657b3e1445414072ce3e45c41d5cc096d7005b14454140487da367c41d5cc0694b677110454140de42b2dbc21d5cc0d45d7e4c104541409c8136dec21d5cc06fc61ffb0f454140f1434a58c01d5cc093e4b9be0f4541409e17dd30c01d5cc0ba23ad4214454140
  bbox:
  - -112.4651126
  - 34.539543
  - -112.4648554
  - 34.5397007
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003229 — Fredericks House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1902-03 Twentieth Century Transitional, 1.5-story wood frame 45ft wide x 70ft deep, roughly rectangular with niches/extensions, primarily gabled roofs with non-intersecting ridges, shingles on roof/gables, cut-stone foundation and porch, stucco major surfaces, decorative mullions, decorated gable beams. Photo viewed: large front cross-gable, dormer, screened porch, chimney, grouped windows. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen d0bdcbc1 (score 16.7, dist 23.3m, area 345.3m2, 17.4m front x 23.6m deep vs 45x70ft=13.7x21.3m plus extensions/porch, west side S Pleasant = even 202, irregular 11-vertex outline matches niches/extensions). identity_held assumptive nearest on correct road side. Chosen GERS `d0bdcbc1-6d4e-4e83-a752-c419a61a639b` v2, score 16.7, dist 23.3 m, area 345.3 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate 05072e0f-b708-4391-a1b5-84f9c8e0933f score 10.2 dist 29.8m area 177.5m2.
Anchor = footprint ring vertex-mean (-112.46498810, 34.53963425), never the NRHP point (-112.46465269999999, 34.53980809500007).
Frame W=17.43 m (front) x D=23.58 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.9, 0.84, 0.72, 1] ROOF=[0.36, 0.31, 0.27, 1] ACCENT=[0.35, 0.28, 0.22, 1] texture=stucco — material-based, not generic tan. Heights eave 3.6 m / total 7.5 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): modelled block shrunk inside oversize footprint to documented 45x70ft (13.7x21.3m); front cross-gable wing enlarged/dominant with grouped front windows and gable brackets; screened porch with stone piers/screen panels; openings only on modelled walls. Identity/footprint held reason unchanged.

## Judge reviews

# Judge — 78003229 Fredericks House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: footprint/model too long and low; large front cross-gable and grouped/screened-porch front do not dominate as in photo
footprintProblem: too-big

## Critique
Nomination/photo: 1.5-story, 45x70ft, niches/extensions, non-intersecting gable ridges, shingled roof/gables, cut-stone foundation/porch, stucco, decorative mullions/gable beams; photo shows big front cross-gable, dormer, screened porch, chimney, grouped windows. Chimney/dormer/porch canopy present, but cross-gable is small at the far end, openings very sparse, stucco/stone distinction weak. Footprint 17.4x23.6m/345m2 exceeds 13.7x21.3m nomination plan even allowing extensions; identity_held.

## Regression / detail check
Chimney and dormer are evidenced; window regularity is fine but count/rhythm under-modelled. No invented turret/signage.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: oversize footprint/identity remains and the large front cross-gable plus screened porch still do not dominate as in the photo
footprintProblem: too-big

### Critique
Fix partially verified: modelled block shrunk to documented 45x70ft, grouped front windows, gable brackets and stone-pier screened porch added, openings now on modelled walls; stucco palette (0.90/0.84/0.72, stucco) with shingled gables matches nomination. In both corner renders the house still reads long and low, the cross-gable is at the far end rather than dominant, screened-porch legibility is weak, and side openings are tiny/sparse. Shrinking the model inside a 17.4x23.6m/345m2 footprint does not cure the footprint/identity mismatch vs the 13.7x21.3m plan, so footprint stays 2.5.

### Regression / detail check
Regression/detail: chimney and dormer retained from stage-3, no invented turret/signage, no floating openings. No unevidenced complexity added; the defect is under-legibility of evidenced cross-gable/porch and bowtie-triangulated small windows.
