---
nrhp_ref: '78003227'
name: First Congregational Church and Parsonage
state: arizona
county: yavapai
city: Prescott
address: 216--220 E. Gurley
gers_id: 6efefa53-2b01-45c8-b5e2-50d801626593
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.46634725
lat: 34.54212061
eave_height_m: 8.0
total_height_m: 18.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003227
sculpt: sculpt.py
anchor:
  lon: -112.46634725
  lat: 34.54212061
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000435f306ed91d5cc08d3a843b61454140af9f596dd91d5cc004e1af6e61454140e7de686cd41d5cc0d400ef2e6145414046d09849d41d5cc0f4d25e8e68454140f64ebb4ed91d5cc024b31fce684541403727405ed91d5cc0d8971183654541403cc7365fdb1d5cc0490b3c9c6545414030bd5873db1d5cc0936d855561454140435f306ed91d5cc08d3a843b61454140
  bbox:
  - -112.4665192
  - 34.5420283
  - -112.466082
  - 34.5422609
publishable: false
footprint_problem: merged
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

# 78003227 — First Congregational Church and Parsonage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

Church 1904 Romanesque Revival, large masonry ~3 stories, asymmetrical massing around square tower, gabled roofs except polygonal east end, semicircular arches in tower corbel table/over windows/above main entry, rebuilt 1916. Parsonage 1899 west of church, wood frame asymmetrical, ~35x50ft, varied shingled roofs, massive jigsaw detailing. Photos PDF viewed. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 6efefa53 (score 57.4, dist 2.4m, area 861.4m2, named First Congregational Church, north side E Gurley = even 216-220). Footprint is merged church (east/main block) + parsonage (west wing); both modelled within footprint, complex flagged. Day House 212 E Gurley candidate f96ecf8a west not used. Chosen GERS `6efefa53-2b01-45c8-b5e2-50d801626593` v3, score 57.4, dist 2.4 m, area 861.4 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate f96ecf8a-2af8-4e9b-828f-2b98a2449214 score 4.0 dist 36.0m area 202.8m2.
Anchor = footprint ring vertex-mean (-112.46634725, 34.54212061), never the NRHP point (-112.46626411499994, 34.54201047500004).
Frame W=40.09 m (front) x D=25.71 m (depth), front at +v, ANG=180°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.62, 0.55, 0.47, 1] ROOF=[0.34, 0.32, 0.31, 1] ACCENT=[0.3, 0.28, 0.25, 1] texture=stone — material-based, not generic tan. Heights eave 8.0 m / total 16.8 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): square tower enlarged to 6.6m square, raised to 16.6m + low pyramidal cap (total 18.7m), corner piers, corbel-table and string bands, arched entry + two arched levels front/sides; parsonage in pale wood-frame material with own porch/windows, distinct from stone church; nave arches front/back. Regression: cap stays a low pyramid on a square tower, no spire/finial invented.

## Judge reviews

# Judge — 78003227 First Congregational Church and Parsonage (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/2.5/2.5/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: square tower is squat with a small pyramidal cap instead of the dominant ~3-story tower the massing revolves around
footprintProblem: merged

## Critique
Nomination: large masonry church ~3 stories, asymmetrical around a square tower, gabled roofs, polygonal east end, semicircular arches in tower corbel table/windows/entry; 1899 wood-frame parsonage west, ~35x50ft, varied shingled roofs, jigsaw detailing. Render is a low sprawling merged mass: tower too short/small, arched openings sparse, polygonal end only hinted, parsonage not legible as a separate wood-frame house. Named footprint (score 57.4) is merged church+parsonage, both attempted, hence footprint 3 not higher.

## Regression / detail check
Silhouette check fails on tower (cap reads as a small spire-like pyramid, not square tower + corbel table); no invented statue/finial. Window arches need regularity.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: nave and parsonage openings remain sparse and the polygonal east end/corbel table are still not legible
footprintProblem: merged

### Critique
Fix verified: square tower is now enlarged/raised (total 18.7m) with corner piers, bands and arched entry/windows, and the parsonage reads as a distinct paler wood-frame mass west of the stone church, per nomination (asymmetrical massing around square tower, gabled roofs, polygonal east end, semicircular arches; 35x50ft parsonage). Stone palette/texture (0.62/0.55/0.47) plausible, renderer texture-blind. Nave walls are still largely blank, arches are small, polygonal end is only hinted, and parsonage jigsaw detail is absent. Named footprint remains merged church+parsonage, capping footprint at 3.

### Regression / detail check
Regression/detail: tower cap stays a low pyramid on a square tower - no spire/finial/statue invented; no evidenced feature deleted vs stage-3 and no floating openings. Silhouette improved, but arch regularity/count and corbel-table detail remain under-modelled rather than over-complicated.
