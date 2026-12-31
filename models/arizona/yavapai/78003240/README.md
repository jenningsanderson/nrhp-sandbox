---
nrhp_ref: '78003240'
name: Martin/Ling House
state: arizona
county: yavapai
city: Prescott
address: 125 N. Pleasant
gers_id: e97b60e9-ee35-479c-9b99-51ea7c4d8ed1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4643025
lat: 34.5422595
eave_height_m: 6.2
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003240.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003240.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003240
sculpt: sculpt.py
anchor:
  lon: -112.4643025
  lat: 34.5422595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062dc0da2b51d5cc036c824236745414062dc0da2b51d5cc0caa99d616a4541405a9d9ca1b81d5cc0caa99d616a4541405a9d9ca1b81d5cc036c824236745414062dc0da2b51d5cc036c8242367454140
  bbox:
  - -112.464394
  - 34.54221
  - -112.464211
  - 34.542309
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003240 — Martin/Ling House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1892-95 Victorian melange, two-story wood frame asymmetrical, truncated hip roof with gable extensions, irregular plan approx 30ft wide x 50ft long to outer limits, shingles + horizontal siding, bell-shaped corner turret and lightly detailed front porch. Photo viewed: wrap porch, cross gable, turret behind. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen e97b60e9 (score 26.0, dist 14.0m, area 183.6m2, 10.9m front x 16.8m deep vs 30x50ft=9.1x15.2m outer limits, east side N Pleasant = odd 125). Duplicate claims by Clark 109/Otis 113 resolved by address order south-to-north (d7292ae9 L-shaped to Otis, this to Martin). identity_held. Chosen GERS `e97b60e9-ee35-479c-9b99-51ea7c4d8ed1` v2, score 26.0, dist 14.0 m, area 183.6 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate d236d80d-03d1-4730-88d7-855fde68178a score 23.5 dist 16.5m area 196.7m2.
Anchor = footprint ring vertex-mean (-112.46430250, 34.54225950), never the NRHP point (-112.46454421399994, 34.542330863000075).
Frame W=10.94 m (front) x D=16.78 m (depth), front at +v, ANG=90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.38, 0.3, 0.24, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.2 m / total 9.2 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): bell-profile turret (wide base, flare band, narrower drum, flared skirt + steep cap, total 10.35m); truncated hip with flat cap plus front/side gable extensions; wrap porch front and side with columns/rails; side/back openings on modelled main walls. Regression: no invented dormers.

## Judge reviews

# Judge — 78003240 Martin/Ling House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: bell-shaped corner turret, truncated hip roof and wrap porch are only approximated; side wall near-blank
footprintProblem: none

## Critique
Nomination/photo: 2-story asymmetrical, truncated hip with gable extensions, irregular ~30x50ft plan, shingles + horizontal siding, bell-shaped corner turret, lightly detailed front porch; photo shows wrap porch, cross gable, turret behind. Render has a round turret with conical cap and a small porch, but turret is a plain cylinder (not bell-shaped, cap reads detached in one view), roof is a simple gable/hip rather than truncated hip with extensions, openings sparse. Footprint 10.9x16.8m vs 9.1x15.2m outer limits is plausible with porch; identity_held address-order assignment.

## Regression / detail check
Turret/porch evidenced; no invented dormers. Silhouette fix is turret profile, not added ornament.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: side lower wall remains largely blank and turret flare/skirt execution is approximate
footprintProblem: none

### Critique
Fix verified: bell-profile turret (wide base, flare band, narrower drum, flared skirt, steep cap), truncated hip with gable extensions and wrap porch with columns/rails now read, matching nomination (2-storey asymmetrical, truncated hip with gable extensions, ~30x50ft, bell-shaped corner turret, front porch). Clapboard/shingle palette plausible, renderer texture-blind. Side openings were added but the long side lower wall is still blank, windows bowtie, and turret bands are heavier than the photo. Address-order identity caps footprint at 3; footprint size itself is plausible with porch.

### Regression / detail check
Regression/detail: turret/porch retained and strengthened, no invented dormers, no floating openings, no deleted evidenced feature vs stage-3. Flare bands are evidenced bell-profile detail, not spurious ornament, but read as dark banding in render.
