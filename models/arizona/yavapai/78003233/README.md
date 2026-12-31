---
nrhp_ref: '78003233'
name: Hazeltine House
state: arizona
county: yavapai
city: Prescott
address: 202 S. Mt. Vernon
gers_id: 3e049078-72ac-4041-a6b5-1f8076908999
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46354752
lat: 34.53964164
eave_height_m: 4.4
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003233
sculpt: sculpt.py
anchor:
  lon: -112.46354752
  lat: 34.53964164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000df56d526a91d5cc062122ee411454140e55bc41ca91d5cc06d585359144541407918ffe3a91d5cc03dd4b66114454140fc9af6dea91d5cc09675a49f1545414049a29751ac1d5cc030687cba15454140cc3b985eac1d5cc0d942908312454140cbf3e0eeac1d5cc0eb7f6f89124541409c6f44f7ac1d5cc0b644d37e10454140fd27c984a91d5cc0f8d73c5810454140208b7e7ea91d5cc04ad05fe811454140df56d526a91d5cc062122ee411454140
  bbox:
  - -112.463682
  - 34.5395613
  - -112.4634468
  - 34.5397256
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003233 — Hazeltine House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1903 Twentieth Century Transitional, large 1.5-story symmetrical massing, rectangular plan except small one-story rear wing, ~50ft deep, first-story walls stuccoed white with red brick quoins at all corners, porch brick columns plus capitaled classical columns, grouped windows/doors with decorative mullions, large simple Shingle-style roof envelope. Photo viewed: front dormer/gable, flat porch roof. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 3e049078 (score 18.6, dist 21.4m, area 313.9m2, 18.2m front x 21.6m deep incl porch/rear wing vs 50ft depth, west side S Mt Vernon = even 202, irregular outline). identity_held assumptive nearest on correct side. Chosen GERS `3e049078-72ac-4041-a6b5-1f8076908999` v2, score 18.6, dist 21.4 m, area 313.9 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate 79633bad-765c-49b0-9eee-63408887e927 score 9.5 dist 30.5m area 220.5m2.
Anchor = footprint ring vertex-mean (-112.46354752, 34.53964164), never the NRHP point (-112.463281715, 34.53982042400003).
Frame W=18.16 m (front) x D=21.57 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.93, 0.91, 0.86, 1] ROOF=[0.42, 0.33, 0.27, 1] ACCENT=[0.55, 0.3, 0.24, 1] texture=stucco — material-based, not generic tan. Heights eave 3.8 m / total 7.8 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): modelled block shrunk to 14.6m wide x 16.4m total depth (50ft-deep plan + porch/rear wing), walls raised to 4.4m and hip lowered so roof no longer swallows house; triple-grouped front windows, grouped side windows, full-height brick quoins, brick piers/capitaled columns. Eave/total now 4.4/7.7m.

## Judge reviews

# Judge — 78003233 Hazeltine House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/2.5/3/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: oversize footprint and huge hip roof swallow the 1.5-story house; grouped windows/doors missing
footprintProblem: too-big

## Critique
Nomination/photo: large 1.5-story symmetrical, ~50ft deep, small rear wing, white stucco first story with red-brick quoins at all corners, brick + capitaled porch columns, grouped windows/doors with decorative mullions, large Shingle-style roof; photo shows front dormer/gable and flat porch roof. Red porch columns/quoins and dormer are hinted, but walls are low and near-blank under an oversized roof and the porch canopy spans too uniformly. Footprint 18.2x21.6m/313.9m2 is far beyond a ~15.2m-deep plan; identity_held.

## Regression / detail check
Dormer/columns evidenced; no spurious features. Openings must become grouped/regular, not scattered singles.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: oversize footprint/identity remains and the large hip roof still dominates the 1.5-storey walls
footprintProblem: too-big

### Critique
Fix verified: block shrunk to 14.6x16.4m, walls raised/hip lowered, triple-grouped front windows, full-height red-brick quoins and brick piers with capitaled columns now read in the front render, matching nomination (white stucco, red quoins at all corners, grouped windows/doors, large Shingle-style roof). Palette white stucco 0.93/0.91/0.86 with brick accent 0.55/0.30/0.24 is evidence-based; renderer texture-blind. Roof still swallows the house, front dormer/gable is small vs photo, and grouped windows triangulate. The 18.2x21.6m/313.9m2 footprint vs ~50ft-deep plan keeps footprint at 2.5.

### Regression / detail check
Regression/detail: dormer, quoins and porch columns retained/strengthened, no spurious features, no floating openings. Added grouping is evidenced; window bowtie triangulation is the detail defect, not added complexity.
