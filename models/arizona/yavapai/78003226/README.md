---
nrhp_ref: '78003226'
name: Elks Building and Theater
state: arizona
county: yavapai
city: Prescott
address: 117 E. Gurley
gers_id: 30215b7f-b240-47aa-9569-e560129a0f92
overture_version: 2
status: held
held_reason: 'identity_held: sub-34 score but footprint dimensions match nomination
  95x125ft'
lon: -112.46777893
lat: 34.54155555
eave_height_m: 11.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003226.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003226.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003226
sculpt: sculpt.py
anchor:
  lon: -112.46777893
  lat: 34.54155555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000062d28492ee1d5cc0d96cf65157454140a1f48590f31d5cc02766625f57454140fa0ed99bf31d5cc09d79de324c454140684d3d1cee1d5cc0bbc09b244c4541402170c916ee1d5cc0300d688e51454140740f6498ee1d5cc0598c15905145414062d28492ee1d5cc0d96cf65157454140
  bbox:
  - -112.4679937
  - 34.5413862
  - -112.4676568
  - 34.5417289
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: sub-34 score but footprint dimensions match nomination
    95x125ft'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003226 — Elks Building and Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1904 Elks Building and Theater: three-story masonry, symmetrical massing, about 95ft wide x 125ft deep, front rental spaces / rear theater, paired windows and colossal-order pilasters, contrasting masonry bands above/below windows. Photos PDF viewed (front/side). Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 30215b7f (score 30.5, dist 9.5m, area 1104.9m2, bbox 30.9x37.9m = 101x124ft vs nomination 95x125ft, south side of E Gurley = odd 117). Higher-scored cbeda194 rejected: named 'Bank Building', 582m2, west across Marina. Dimension convergence strong; identity_held only for sub-34 score. Chosen GERS `30215b7f-b240-47aa-9569-e560129a0f92` v2, score 30.5, dist 9.5 m, area 1104.9 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate cbeda194-2bc3-47c1-9404-eb45a72668a1 score 30.6 dist 22.5m area 582.0m2.
Anchor = footprint ring vertex-mean (-112.46777893, 34.54155555), never the NRHP point (-112.46793547099998, 34.541814714000054).
Frame W=30.89 m (front) x D=37.88 m (depth), front at +v, ANG=0°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.58, 0.36, 0.28, 1] ROOF=[0.35, 0.34, 0.33, 1] ACCENT=[0.25, 0.22, 0.2, 1] texture=brick — material-based, not generic tan. Heights eave 11.0 m / total 11.6 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): colossal pilasters widened/deepened in dark accent with trim capitals/bases on front and both long sides; contrasting bands deepened; paired windows + ground openings in six bays on both sides and back, so no blank front/side wall. Regression: window pairs stay regular; no signage lettering added.

## Judge reviews

# Judge — 78003226 Elks Building and Theater (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/2.5/4/3.5 = 3.30
Verdict: HELD
Largest discrepancy: colossal-order pilasters and contrasting masonry bands barely read; much of the front/side wall is blank
footprintProblem: none

## Critique
Nomination: 3-story masonry, ~95x125ft, paired windows + colossal pilasters, contrasting bands above/below windows. Footprint 30.9x37.9m (101x124ft) converges well and height is right; front render shows paired windows in part of the facade, but pilaster rhythm/banding is faint, one front portion and the long side are near-blank, and the roof is a featureless slab. Red-brick texture is the right material family.

## Regression / detail check
Window pairs are regular where present; no spurious signage/ornament. Regression risk is under-detailing: bands/pilasters must be strengthened without irregular window shapes.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: blank wall lengths remain at the ends of the front/side elevations and the low pyramid roof reads less flat/parapeted than the photo
footprintProblem: none

### Critique
Fix verified: colossal pilasters with capitals/bases and contrasting bands now read on front and both long sides, with regular paired windows in six bays, matching the nomination (3-storey masonry, ~95x125ft, paired windows, colossal pilasters, contrasting bands). Footprint 30.9x37.9m converges with 95x125ft and red-brick palette/texture (0.58/0.36/0.28, brick) is correct family; renderer is texture-blind. Held back from higher by blank end-wall lengths and the pyramid roof silhouette. Pass bar met exactly (mean 3.50, none below 3, footprint 3.5).

### Regression / detail check
Regression/detail: window pairs stay regular rectangles, no signage lettering or ornament invented, no floating openings. Pilaster/band accent is very dark and heavy in render (contrasting masonry is evidenced, so not unevidenced complexity), but it is stronger than the photo's masonry contrast.
