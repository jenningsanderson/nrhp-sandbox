---
nrhp_ref: '78003250'
name: Robinson, A. W., Building
state: arizona
county: yavapai
city: Prescott
address: 115 N. Grove
gers_id: 59f723b1-40e6-4635-8dc2-10f3e843c933
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.47620465
lat: 34.54265985
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003250
sculpt: sculpt.py
anchor:
  lon: -112.47620465
  lat: 34.54265985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c847e6ec781e5cc048c08d3974454140c2e6d2ae781e5cc0b76fffdb7645414038b23c597b1e5cc0e7d9f687774541403e1350977b1e5cc0772a85e574454140c847e6ec781e5cc048c08d3974454140
  bbox:
  - -112.4762934
  - 34.5426094
  - -112.4761159
  - 34.5427103
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003250 — Robinson, A. W., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1899 Victorian melange residence, 2.5-story wood frame asymmetrical irregular plan, polygonal roofs, horizontal siding, windows articulated by structural framing, pronounced horizontal eaves with brackets, round turret at northwest corner, paired porch columns. Photo viewed: conical turret spire, porch, bay, small chimney. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 59f723b1 (score 18.0, dist 22.0m, area 135.7m2, 11.2m front x 16.3m deep, east side N Grove = odd 115). West candidate a1df4f72 rejected wrong side; named tea-shop candidate c1723909 south-east rejected. identity_held assumptive nearest on correct side. Chosen GERS `59f723b1-40e6-4635-8dc2-10f3e843c933` v2, score 18.0, dist 22.0 m, area 135.7 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate a1df4f72-3576-46bd-9441-fbf5d7f8d142 score 15.7 dist 24.3m area 536.5m2.
Anchor = footprint ring vertex-mean (-112.47620465, 34.54265985), never the NRHP point (-112.47648192899999, 34.54250690600003).
Frame W=11.15 m (front) x D=16.28 m (depth), front at +v, ANG=90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.4, 0.33, 0.28, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.8 m / total 10.2 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): polygonal pyramid roof facet + front cross-gable over hip, projecting two-storey bay with polygonal cap, bracketed pronounced eaves (brackets + deep band front/sides), turret windows, side/back openings filled in regular bays on modelled walls. Turret spire/chimney retained as evidenced.

## Judge reviews

# Judge — 78003250 Robinson, A. W., Building (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: polygonal roofs, bay window and bracketed pronounced eaves are simplified and side openings are sparse
footprintProblem: none

## Critique
Nomination/photo: 2.5-story asymmetrical irregular plan, polygonal roofs, horizontal siding, windows articulated by structural framing, pronounced horizontal bracketed eaves, round NW turret, paired porch columns; photo shows conical turret spire, porch, bay, small chimney. Render has turret + spire, porch and chimney at plausible scale (11.2x16.3m), but main roof is a simple hip/gable, bay/brackets/eave emphasis weak, side wall near-blank. Identity_held assumptive nearest on correct side.

## Regression / detail check
Turret spire and chimney are evidenced silhouette features (spire is correct here, not a statue/finial error); windows regular but too few.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: polygonal roof form is still approximated by hip plus cross-gable and rear wall is blank
footprintProblem: none

### Critique
Fix verified: polygonal pyramid facet and front cross-gable over hip, projecting two-storey bay with polygonal cap, bracketed pronounced eaves, turret windows and regular side/back bays added; round NW turret with conical spire, porch and chimney retained, matching nomination/photo. White clapboard palette (0.92/0.90/0.84) plausible, renderer texture-blind. Roof still does not fully read as polygonal, eave band is a heavy dark line, turret glazing is weak and rear wall blank. Assumptive identity caps footprint at 3, leaving the mean just below the pass bar.

### Regression / detail check
Regression/detail: turret spire is evidenced silhouette (correctly a spire here, not a statue/finial error), chimney retained, no floating openings or invented ornament. Side windows are more regular than stage-3 though some bowtie triangulation persists.
