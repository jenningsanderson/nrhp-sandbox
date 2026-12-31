---
nrhp_ref: '78003252'
name: Hill, Sam, Hardware
state: arizona
county: yavapai
city: Prescott
address: 154 S. Montezuma
gers_id: f916e43f-b2c2-452c-991a-2cc8713bc92f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.47064039
lat: 34.54079411
eave_height_m: 5.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003252
sculpt: sculpt.py
anchor:
  lon: -112.47064039
  lat: 34.54079411
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000a770a9ef211e5cc04d1421753b454140424c78f8211e5cc0a22424d23645414030e186ce211e5cc0d2a8c0c9364541400dc68844211e5cc06d6d86c036454140b1378cdd191e5cc0267909a9364541400b3bd6d6191e5cc02367614f3b4541405698631e1e1e5cc06b5bde663b454140a770a9ef211e5cc04d1421753b454140
  bbox:
  - -112.4708234
  - 34.5407306
  - -112.4703271
  - 34.540877
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003252 — Hill, Sam, Hardware

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

Sam Hill Hardware, main construction completed 1901, late territorial brick commercial, composite over three lots, 75ft wide x 150ft deep, front facade approx 18ft high, masonry pilasters demarcate three bays, large plate glass between pilasters, upper facade approx 2/5 decorated brick string courses and panels, sign band in photo. Photos PDF viewed (front facade from east). Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen f916e43f (score 30.3, dist 9.7m, area 715.6m2, depth 45.5m=149ft matching 150ft nomination depth, front 16.2m narrower than 75ft width - footprint split, adjacent 4689bfdb north set back from frontage not merged). West side S Montezuma = even 154. identity_held split-footprint. Chosen GERS `f916e43f-b2c2-452c-991a-2cc8713bc92f` v1, score 30.3, dist 9.7 m, area 715.6 m², sources OpenStreetMap. Next candidate 4689bfdb-f217-441b-ab41-f9b0bc68770b score 30.0 dist 10.0m area 360.7m2.
Anchor = footprint ring vertex-mean (-112.47064039, 34.54079411), never the NRHP point (-112.47022185399999, 34.54084876300004).
Frame W=16.18 m (front) x D=45.51 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.55, 0.31, 0.25, 1] ROOF=[0.36, 0.34, 0.32, 1] ACCENT=[0.68, 0.58, 0.47, 1] texture=brick — material-based, not generic tan. Heights eave 5.5 m / total 5.9 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): three-bay composition strengthened within split-footprint width — deep wide pilasters with trim capitals/bases, taller/wider plate glass, framed upper brick panels, deeper string courses, larger sign band (no lettering), parapet cornice, regular long-side openings. Front cannot be widened to documented 75ft without the adjacent split footprint; identity_held unchanged.

## Judge reviews

# Judge — 78003252 Hill, Sam, Hardware (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2.5/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: split footprint gives a front narrower than the 75ft three-bay facade; sign band, pilasters and decorated upper brick panels barely read
footprintProblem: too-small

## Critique
Nomination/photo: 1901 late-territorial brick commercial, 75ft wide x 150ft deep, front facade ~18ft high, masonry pilasters demarcating three bays, large plate glass between pilasters, upper ~2/5 decorated brick string courses/panels, sign band in photo. Depth 45.5m matches 150ft and storefront glazing + brick texture are right, but front is only 16.2m vs 22.9m, so the three-bay composition is compressed/missing width, long side is blank, sign band/panel detail weak. Identity_held split footprint (adjacent northern footprint not merged).

## Regression / detail check
No lettering invented on sign band (correct); storefront panes regular. Fix is width/bay count, not added signage text.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: split footprint front (16.2m) remains narrower than the documented 75ft three-bay facade
footprintProblem: too-small

### Critique
Fix verified within the split width: deep wide pilasters with capitals/bases, taller/wider plate glass, framed upper brick panels, deeper string courses, larger sign band without lettering, parapet cornice and regular long-side openings now read, matching nomination (1901 brick commercial, 75x150ft, ~18ft facade, pilasters demarcating three bays, plate glass, decorated upper brick panels). Brick palette/texture (0.55/0.31/0.25) is correct; renderer texture-blind. Honest split-footprint cap applies: depth 45.5m matches 150ft but front cannot reach 22.9m without the adjacent footprint, so footprint fit is 2.5 and verdict HELD; long side also remains mostly blank and roof reads as a low pyramid rather than flat.

### Regression / detail check
Regression/detail: no lettering invented on the sign band (correct), storefront panes regular, no floating openings, no evidenced feature deleted vs stage-3. Added pilaster/panel complexity is nomination-evidenced.
