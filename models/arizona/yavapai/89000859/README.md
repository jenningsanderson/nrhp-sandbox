---
nrhp_ref: '89000859'
name: Mayer Business Block
state: arizona
county: yavapai
city: Mayer
address: Oak St. and Central Ave.
gers_id: 188fba88-7e67-4ba9-bdc7-57acd321e5f2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.233459575
lat: 34.3983236
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000859
sculpt: sculpt.py
anchor:
  lon: -112.233459575
  lat: 34.3983236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002203878f00e5cc069119bd9f832414097587446ef0e5cc0fbd23659fe3241402bf86d88f10e5cc0302878afff324140601f9dbaf20e5cc09e66dc2ffa32414002203878f00e5cc069119bd9f8324140
  bbox:
  - -112.233565
  - 34.3982193
  - -112.2333542
  - 34.3984279
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000859 — Mayer Business Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting re-judge after stage-5 fix (stage-3 judge scores in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

1902 Mayer Business Block: four adjacent 1-story Panel Brick Commercial structures (widths 27/25/28/15 ft, height 15 ft), decorative brick parapet trim with sign bands, flat built-up roofs except building two rear end-gable, recessed double entries on buildings 2-3, bent-glass window, segmental-arch side/rear openings. Photo p.1 viewed: white-painted brick parapet storefronts.

## Match decision

Chosen GERS `188fba88-7e67-4ba9-bdc7-57acd321e5f2` v2, score 21.3, dist 18.7 m,
area 265.1 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 21.3, 18.7m, 265m2 (19.8x13.5m); narrower than full 95ft block, so partial/merged footprint; four storefront divisions modelled on its modelled front wall, assumptive.
Margin vs next listed candidate score: 13.0. Anchor = footprint ring
vertex-mean (-112.233459575, 34.3983236), never the NRHP point [-112.23315962399994, 34.39843761100008].
Identity flag (stage 3): identity_held: partial block footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 70°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

5. Fix (judge 3.40 HELD, largest: 19.8 m footprint vs documented 95 ft block): model kept within footprint (not overshot); four storefronts re-proportioned to documented 27/25/28/15 ft widths with pilasters at true divisions, separate blank sign-band + panel-brick parapet frame per building, recessed double entries with cheeks on buildings 2-3, bent-glass cylinder window with kickplate + denticular cornice on building 2, kickplates under storefront glass, paired segmental-arch rear casements, building-2 rear end-gable aligned to its bay and raised. Caveat: footprint remains too-small/partial block; original shed porch roof not modelled (would overshoot footprint).

Heights eave 4.6 m / total 5.4 m from nomination
stories/dimensions and photo proportion. Palette wall [0.88, 0.8, 0.68, 1], roof
[0.3, 0.28, 0.26, 1], accent [0.22, 0.18, 0.15, 1], texture brick — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 89000859

Scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint is only 19.8 m wide versus the documented 95 ft (29 m) four-building block, compressing all four storefronts
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Four storefront divisions, pilasters, sign band, parapet and recessed-type entries read clearly; white/cream painted brick matches photo. Recessed entries, bent-glass window and segmental-arch detail are only approximated, and the small rear gable bump is weakly legible.

Regression/detail check: Storefront bays are regular; sign band has no invented lettering. No chimneys/dormers invented. Compression, not added complexity, is the defect.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: 19.8 m partial-block footprint is too small for the documented 95 ft four-building block, compressing all storefronts
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Four storefronts re-proportioned to documented 27/25/28/15 ft widths with pilasters at true divisions, separate sign-band/panel-brick parapet frames, recessed double entries with cheeks on buildings 2-3, bent-glass cylinder window/kickplates/denticular cornice, segmental-arch rear casements and raised building-2 rear gable match Section 7/photo. White/cream painted-brick palette from README.

Regression/detail check: No regression: bays regular, sign bands blank (no invented lettering), no invented chimneys/dormers. Added detail is documented; footprint compression/partial identity holds it.
