---
nrhp_ref: '78003251'
name: Sacred Heart Catholic Church and Rectory
state: arizona
county: yavapai
city: Prescott
address: 208 N. Marina
gers_id: 421988c9-9d65-4309-86e2-f4ca46c0d428
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4675865
lat: 34.54401975
eave_height_m: 7.5
total_height_m: 12.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003251
sculpt: sculpt.py
anchor:
  lon: -112.4675865
  lat: 34.54401975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003ef90505ef1d5cc031d0b52fa0454140a6e727e6ea1d5cc0011e0714a04541404ccdd4daea1d5cc09ad024b1a4454140e5deb2f9ee1d5cc0c982d3cca44541403ef90505ef1d5cc031d0b52fa0454140
  bbox:
  - -112.4677136
  - 34.5439477
  - -112.4674594
  - 34.5440918
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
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

# 78003251 — Sacred Heart Catholic Church and Rectory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1894-96 Gothic Revival brick church, symmetrical about east-west axis, pointed arches, decorative brickwork, rough-cut stone with brick ornament, original 115ft steeple destroyed by lightning 1930 (not modelled), stained glass removed late 1960s. Rectory north, adjoining by enclosed walkway, symmetrical two-story masonry (1915). Photo viewed from SE: flat-topped tower, steep nave, rectory with porch. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 421988c9 (score 24.7, dist 15.3m, area 359.0m2, 23.3m E-W x 15.9m N-S, west side N Marina = even 208). East candidate e8dd4159 1020m2 rejected wrong side. Footprint treated as merged church+rectory complex; both modelled, identity_held. Chosen GERS `421988c9-9d65-4309-86e2-f4ca46c0d428` v1, score 24.7, dist 15.3 m, area 359.0 m², sources OpenStreetMap. Next candidate e8dd4159-a8e7-4f12-a399-a893b25ae2ff score 19.4 dist 20.6m area 1020.4m2.
Anchor = footprint ring vertex-mean (-112.46758650, 34.54401975), never the NRHP point (-112.46729501399994, 34.543968636000045).
Frame W=15.93 m (front) x D=23.31 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.52, 0.3, 0.24, 1] ROOF=[0.34, 0.31, 0.29, 1] ACCENT=[0.72, 0.66, 0.57, 1] texture=brick — material-based, not generic tan. Heights eave 7.5 m / total 12.05 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): tower walls/cap in brick/roof materials with only thin stone corner strips and string bands (no pale-trim tower); rectory in paler masonry with porch/rail and side windows, enclosed walkway with shed roof and window, distinct from nave. Regression: destroyed 1930 steeple still not modelled; arches regular.

## Judge reviews

# Judge — 78003251 Sacred Heart Catholic Church and Rectory (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: tower renders in pale trim material and rectory/walkway distinction is weak within the merged footprint
footprintProblem: merged

## Critique
Nomination/photo: 1894-96 Gothic Revival brick church symmetrical about E-W axis, pointed arches, decorative brickwork, rough-cut stone + brick ornament, original 115ft steeple destroyed 1930 (correctly not modelled), 1915 two-story masonry rectory north adjoining by enclosed walkway; photo from SE shows flat-topped tower, steep nave, rectory with porch. Render has flat-topped tower, steep nave, pointed-arch windows and a lower rectory mass, but tower material reads pale/trim instead of brick/stone, decorative brickwork absent, walkway/rectory porch weak. Merged church+rectory footprint, identity_held.

## Regression / detail check
Correctly no steeple/spire invented after 1930 loss; arched windows regular. Material fix must not add ornament without evidence.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: tower still barely rises above the nave ridge vs the photo and decorative brickwork is absent
footprintProblem: merged

### Critique
Fix verified: tower walls/cap are now brick/roof materials with only thin stone corner strips/string bands (no pale-trim tower in palette terms; renderer texture-blind so walls read tan), rectory is paler masonry with porch/rail and side windows, and the enclosed walkway with shed roof/window distinguishes it from the nave. Pointed-arch windows, steep nave and flat-topped tower match nomination/photo; brick palette 0.52/0.30/0.24 with stone accent 0.72/0.66/0.57 is evidence-based. Tower dominance and decorative brickwork/rough-cut stone ornament remain weak. Merged church+rectory footprint caps footprint at 3.

### Regression / detail check
Regression/detail: destroyed 1930 steeple correctly still not modelled - no spire invented; arches regular, no floating openings, no evidenced feature deleted vs stage-3. Detail gap is under-modelled brick ornament, not added complexity.
