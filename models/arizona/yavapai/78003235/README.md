---
nrhp_ref: '78003235'
name: Hill House
state: arizona
county: yavapai
city: Prescott
address: 144 S. Park
gers_id: 0699ef44-cda1-4990-b92d-71b043b9481d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.47774747
lat: 34.54105095
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003235
sculpt: sculpt.py
anchor:
  lon: -112.47774747
  lat: 34.54105095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000446f4caa911e5cc0c238132e3f454140e50aef72911e5cc008f30d3b42454140a88aa9f4931e5cc013b534b7424541405bbf4f0b941e5cc0fcd4c2764145414078d55e9f941e5cc0c146489341454140250516c0941e5cc0272c96c73f454140446f4caa911e5cc0c238132e3f454140
  bbox:
  - -112.477829
  - 34.5409906
  - -112.4776275
  - 34.5410985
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

# 78003235 — Hill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1906 Twentieth Century Transitional, 2.5-story wood frame symmetrical massing roughly rectangular plan, bay window south, carport north, one-story wing west, gabled roof with single central gable extending through eave line with drop-arch cutout, classical-capital porch columns. Photo viewed: central front gable, full porch, paired upper windows. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 0699ef44 (score 23.1, dist 16.9m, area 166.2m2, Overture height 7.14m supporting 2.5 stories, west side S Park = even 144). South candidate 0e30ca40 larger/no height rejected as neighbour. identity_held assumptive. Chosen GERS `0699ef44-cda1-4990-b92d-71b043b9481d` v2, score 23.1, dist 16.9 m, area 166.2 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate 0e30ca40-36e4-4ce9-bc48-f6d419719d23 score 21.6 dist 18.4m area 235.9m2.
Anchor = footprint ring vertex-mean (-112.47774747, 34.54105095), never the NRHP point (-112.47745391399997, 34.54100106300007).
Frame W=11.93 m (front) x D=18.48 m (depth), front at +v, ANG=-90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.3, 0.28, 0.27, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.8 m / total 9.6 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): central gable drop-arch enlarged with trim surround and pendant drop; south bay full-height with hipped cap, north carport open slab on posts, west wing in paler siding with own openings; paired upper windows moved clear of gable projection (bowtie overlap removed), all openings on modelled walls. Regression: no invented dormers/turret.

## Judge reviews

# Judge — 78003235 Hill House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: central gable's drop-arch cutout and the south bay / north carport / west wing variations are not legible
footprintProblem: none

## Critique
Nomination/photo: 2.5-story symmetrical, bay south, carport north, one-story wing west, gabled roof with single central gable through the eave line with drop-arch interior, classical porch columns; photo shows central front gable, full porch, paired upper windows. Render has front gable, full porch and paired-ish windows at right height, but drop arch absent, side variations ambiguous (wing/carport read as generic appendages), and some windows render as irregular bowties. Identity_held assumptive match; Overture height supports form.

## Regression / detail check
No invented turret/dormers. Window regularity needs checking in fix — paired upper windows should stay paired rectangles.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: side/rear walls remain largely blank and south bay/north carport/west wing still read as generic appendages
footprintProblem: none

### Critique
Fix verified: central gable drop-arch enlarged with trim/pendant, full porch with classical columns, paired upper windows clear of the gable, south bay with hipped cap, north carport slab on posts and paler west wing all present, matching nomination (2.5-storey symmetrical, central gable through eave with drop arch, bay south/carport north/wing west). White clapboard palette plausible, renderer texture-blind. Side/rear elevations are still near-blank, appendages are generic, and several windows render as bowties. Assumptive identity caps footprint at 3.

### Regression / detail check
Regression/detail: no invented dormers/turret, no evidenced feature deleted, no floating openings; stage-3 bowtie overlap at the gable is reduced but side-window triangulation remains. Porch/carport roofs are heavy dark slabs (roof material).
