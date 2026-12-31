---
nrhp_ref: "78003245"
name: Otis House
state: arizona
county: yavapai
city: Prescott
address: 113 N. Pleasant
gers_id: d7292ae9-3087-4aad-a46b-a1c953429f8a
overture_version: 2
status: held
held_reason: "awaiting re-judge after stage-5 fix; identity_held: L-plan match but large footprint, Clark House duplicate-claim risk"
lon: -112.46417433
lat: 34.54207800
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003245
sculpt: sculpt.py
anchor:
  lon: -112.46417433
  lat: 34.54207800
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097033dd4b61d5cc0dbc35e286045414051d9b0a6b21d5cc0dbc35e286045414051d9b0a6b21d5cc0732ec55565454140791edc9db51d5cc0732ec55565454140791edc9db51d5cc009e066f16245414097033dd4b61d5cc009e066f16245414097033dd4b61d5cc0dbc35e2860454140
  bbox:
  - -112.464284
  - 34.541997
  - -112.464029
  - 34.542155
---

# 78003245 — Otis House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1877 frame Gothic Revival influence, two-story, originally L-shaped plan long axis perpendicular to street presenting gable as major feature, pointed Gothic window in front gable and side gables, main facade bay window and simple entry porch, curved brackets under eaves, steeply pitched roof. Photo viewed: steep cross-gables, Gothic windows, bay+porch. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen d7292ae9 (score 16.0, dist 24.0m, area 353.6m2, L-shaped 7-vertex outline matching text L-plan, east side N Pleasant = odd 113, centroid latitude aligns NRHP point). Duplicate claims Clark 109/Martin 125: Martin assigned e97b60e9 north; Clark (other tranche) may claim this L footprint - duplicate risk flagged for coordinator. identity_held; footprint large, may include additions/merged mass. Chosen GERS `d7292ae9-3087-4aad-a46b-a1c953429f8a` v2, score 16.0, dist 24.0 m, area 353.6 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate e97b60e9-ee35-479c-9b99-51ea7c4d8ed1 score 22.4 dist 17.6m area 183.6m2.
Anchor = footprint ring vertex-mean (-112.46417433, 34.54207800), never the NRHP point (-112.46454318699995, 34.54210958600004).
Frame W=17.47 m (front) x D=23.38 m (depth), front at +v, ANG=90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.78, 0.72, 0.63, 1] ROOF=[0.35, 0.32, 0.3, 1] ACCENT=[0.24, 0.22, 0.2, 1] texture=clapboard — material-based, not generic tan. Heights eave 5.8 m / total 9.4 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): modelled L shrunk inside oversize footprint to 12.6x16.2m, steep front gable raised (eave 6.0/total 10.2m) so it dominates; Gothic windows enlarged front/side gables; two-storey bay, entry porch and eave brackets strengthened; openings only on modelled walls. Identity/duplicate-claim held reason unchanged.
