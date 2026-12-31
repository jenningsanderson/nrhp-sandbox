---
nrhp_ref: '78003237'
name: Lawler-Hetherington Double House
state: arizona
county: yavapai
city: Prescott
address: 223 E. Union
gers_id: 502d195d-c049-4818-87b4-c696d5953e67
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.467025
lat: 34.54059667
eave_height_m: 6.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003237
sculpt: sculpt.py
anchor:
  lon: -112.467025
  lat: 34.54059667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003fc8b260e21d5cc04015376e314541403fc8b260e21d5cc00ef5bbb0354541408bfd65f7e41d5cc00ef5bbb0354541408bfd65f7e41d5cc01d739eb12f454140c74961dee31d5cc01d739eb12f454140c74961dee31d5cc04015376e314541403fc8b260e21d5cc04015376e31454140
  bbox:
  - -112.4671
  - 34.540518
  - -112.466942
  - 34.540701
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003237 — Lawler-Hetherington Double House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1894 Double House, two-story wood frame symmetrical massing, common wall divides along north-south axis, entry to each unit from east or west side marked by porch under second-story extension, plan excluding porches approx 45ft square, low-profile roof central hipped with secondary hipped/gabled portions, no ornamental detailing, clapboard primary material. Photo viewed: low hip roof, side porch, chimney. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 502d195d (score 20.9, dist 19.1m, area 244.2m2; main north block 14.5x14.4m = 47ft square vs nomination 45ft square excl porches, plus rear wing in footprint L-shape; south side E Union = odd 223, NRHP point longitude inside footprint span). Same GERS was nearest for Marks 203/Peter 211 but rejected for them (west lots, no footprint); see report. identity_held. Chosen GERS `502d195d-c049-4818-87b4-c696d5953e67` v2, score 20.9, dist 19.1 m, area 244.2 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate 724262d8-97bc-4860-9639-522decddf61f score 14.9 dist 25.1m area 160.7m2.
Anchor = footprint ring vertex-mean (-112.46702500, 34.54059667), never the NRHP point (-112.46698252399995, 34.54087369400003).
Frame W=14.49 m (front) x D=20.23 m (depth), front at +v, ANG=0°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.89, 0.85, 0.77, 1] ROOF=[0.36, 0.33, 0.31, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.2 m / total 8.2 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): twin east/west entry porches mirrored with decks, columns, roofs, steps and second-storey extension boxes above each porch with outer windows; floating rear opening removed — rear window now on rear-wing back wall, side windows on main-block side segments only. Ornament correctly still absent.

## Judge reviews

# Judge — 78003237 Lawler-Hetherington Double House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/2.5/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: twin side-entry porches under second-story extensions are not both legible and one opening floats detached below the wall
footprintProblem: complex

## Critique
Nomination/photo: 2-story symmetrical double house, common N-S wall, entries east/west each marked by porch under second-story extension, ~45ft square excl. porches, low central hip + secondary hip/gable, no ornament, clapboard; photo shows low hip, side porch, chimney. Low hip + chimney + one small side porch are present and main block 14.5x14.4m matches 45ft square, but the mirrored twin-entry logic is weak, walls are sparse/blank, rear L-wing complicates the square plan, and a detached opening floats at the base in the standard render. Identity_held shared-nearest assignment.

## Regression / detail check
Chimney evidenced, ornament correctly absent. Floating opening is a placement regression; fix must mirror porches/openings symmetrically.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: openings remain sparse/tiny on largely blank walls; twin-entry logic is only legible by combining both corner views
footprintProblem: complex

### Critique
Fix verified: twin east/west entry porches are mirrored with decks, columns, roofs, steps and second-storey extension boxes, and the stage-3 floating rear opening is gone. Low central hip, chimney, plain clapboard palette (0.89/0.85/0.77) and absence of ornament match nomination (2-storey symmetrical double house, ~45ft square excl. porches, side entries under extensions). Walls remain blank with sparse small windows and the rear L-wing complicates the square plan, hence footprintProblem complex and footprint 3 (main block 14.5x14.4m does match 45ft square).

### Regression / detail check
Regression/detail: floating opening fixed, ornament correctly still absent, chimney retained, no unevidenced complexity. Window count/rhythm is under-modelled; openings that exist are regular and on modelled walls.
