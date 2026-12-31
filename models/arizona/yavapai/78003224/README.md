---
nrhp_ref: '78003224'
name: Drake House
state: arizona
county: yavapai
city: Prescott
address: 137 N. Mt. Vernon
gers_id: a929fbef-9f6a-4a8f-b0ab-1d1e9b090745
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.462848
lat: 34.542444
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003224
sculpt: sculpt.py
anchor:
  lon: -112.462848
  lat: 34.542444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000068791edc9d1d5cc07ba4c16d6d45414068791edc9d1d5cc0d844662e70454140070951bea01d5cc0d844662e70454140070951bea01d5cc07ba4c16d6d45414068791edc9d1d5cc07ba4c16d6d454140
  bbox:
  - -112.462936
  - 34.542402
  - -112.46276
  - 34.542486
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

# 78003224 — Drake House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

1901-02 two-and-one-half-story wood-frame Classical Revival influence, symmetrical massing, roughly rectangular plan, diamond-mullion windows, garlands above bay window, paired/single porch columns, broad L-shaped front porch topped with ornamental-railed deck (no interior access), front elevation from west in Photos PDF (viewed). Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen a929fbef (score 19.3, dist 20.7m, area 149.8m2, 9.3m front x 16.1m deep, east side of N Mt Vernon = odd 137). Nearest d8c6e51a rejected: it aligns latitudinally with Blumberg House 143 N Mt Vernon (78003217, score 22.1/dist 17.9) north of Drake; a929 is the next house south in address order. identity_held assumptive. Chosen GERS `a929fbef-9f6a-4a8f-b0ab-1d1e9b090745` v2, score 19.3, dist 20.7 m, area 149.8 m², sources OpenStreetMap, Microsoft ML Buildings. Next candidate d8c6e51a-f253-4af7-9a10-5cbb1e0787b0 score 20.5 dist 19.5m area 221.4m2.
Anchor = footprint ring vertex-mean (-112.46284800, 34.54244400), never the NRHP point (-112.46315057299995, 34.54254300300005).
Frame W=9.29 m (front) x D=16.14 m (depth), front at +v, ANG=90°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.92, 0.9, 0.84, 1] ROOF=[0.3, 0.28, 0.27, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 6.8 m / total 9.2 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): projecting two-storey bay with side lights, garland band and diamond/disc mullion cue; paired columns, deep porch fascia and taller/denser ornamental deck rail; paired upper front windows; side/back openings moved onto modelled main walls. Regression: no new dormers/chimneys/ornament beyond nomination.

## Judge reviews

# Judge — 78003224 Drake House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: broad front porch with ornamental-railed deck, bay window and diamond mullions are not legible; model reads as a plain hip-roofed box
footprintProblem: none

## Critique
Nomination: 2.5-story wood-frame, symmetrical, diamond-patterned mullions, garlands above bay window, paired/single porch columns, broad porch topped with ornamental railing. Render (both corners) shows correct height/rectangular mass and a flat porch canopy, but no projecting bay, no deck railing as a silhouette feature, and sparse plain windows; front symmetry is weak. White/cream clapboard texture + dark roof plausible (B&W photo, colour inferred). Footprint 9.3x16.1m plausible but identity_held assumptive address-order match (score 19.3), so footprint capped at 3.

## Regression / detail check
Windows are regular rectangles but too few and diamond mullions absent; no invented dormers/chimneys (good), but porch columns/rail simplification is a detail loss, not added complexity.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: bay window/diamond mullions still read as triangulated clutter and side/rear lower walls are near-blank
footprintProblem: none

### Critique
Stage-5 fix verified in opposite-corner render: projecting two-storey bay, paired porch columns, deep fascia and ornamental deck rail now legible against the nomination (2.5-storey symmetrical wood frame, diamond mullions, garlands over bay, broad porch with railed deck). Massing/hip roof and white clapboard palette (WALL 0.92/0.90/0.84, clapboard texture; renderer tan/texture-blind) are right, but the bay glazing triangulates into bowtie shapes, garland/diamond detail is only a cue, and the long side/rear lower walls remain sparse. Footprint 9.3x16.1m is plausible but the assumptive address-order identity caps footprint fit at 3.

### Regression / detail check
Regression/detail: no evidenced feature deleted vs stage-3, no invented dormer/chimney, no floating openings in either corner view. Added bay/rail complexity is nomination-evidenced; porch roof is a heavy near-black slab (dark roof material, not a separate black band defect) and window regularity is the remaining detail weakness.
