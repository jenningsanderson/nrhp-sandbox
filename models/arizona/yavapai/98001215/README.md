---
nrhp_ref: '98001215'
name: Kirkland Store
state: arizona
county: yavapai
city: Kirkland
address: Main St.,corner Iron Springs Rd. and Kirkland Jct. Rd.
gers_id: 81aaf664-fa35-4a91-87ce-cb7e4a980f93
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.70915921666666
lat: 34.417194099999996
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001215
sculpt: sculpt.py
anchor:
  lon: -112.70915921666666
  lat: 34.417194099999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000092393bbe622d5cc046d9b6836c3541401fce0d97662d5cc0ad6818e3683541407fae6cd5642d5cc01a31b3cf6335414069d43208622d5cc0b45fd27366354140f8359204612d5cc0f155e18563354140b71b8ef85f2d5cc0f09760826435414092393bbe622d5cc046d9b6836c354140
  bbox:
  - -112.7093866
  - 34.4170997
  - -112.7089826
  - 34.4173741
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

# 98001215 — Kirkland Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting re-judge after stage-5 fix (stage-3 judge scores in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

1923 Kirkland Store: poured-concrete western Boomtown false-front, L-shaped 100x72.5 ft with 29x33 ft ell, nearly flat built-up roof, two flat-topped pediments (main + bar), three front entrances (central inset double doors), 6/6 and multi-pane windows, reconstructed front porch roof on rough posts, balcony added 1994/95 after 1890s photo. Photos viewed (historic false-front + balcony).

## Match decision

Chosen GERS `81aaf664-fa35-4a91-87ce-cb7e4a980f93` v3, score 10.7, dist 29.3 m,
area 566.7 m², sources OpenStreetMap, Microsoft ML Buildings. REJECT nearest 95m2 (13.4x7.3m, far too small for 100x72.5ft store); chosen candidate 567m2 L outline 31x25m at 29.3m by size/shape convergence, score 10.7.
Margin vs next listed candidate score: -16.3. Anchor = footprint ring
vertex-mean (-112.70915921666666, 34.417194099999996), never the NRHP point [-112.709578739, 34.417008545000044].
Identity flag (stage 3): identity_held: size-convergence reassignment, nearest rejected.

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-block(s) on footprint axes (u at 30°),
   roof form per nomination; cross-gable/porch volumes kept as separate
   intersecting/attached volumes where documented, not collapsed to bbox.
2. Openings/features: bay rhythm, doors and windows on modelled walls only.
3. Refinement: parapets/bands, porches attached and legible, chimneys/dormers
   only where evidenced, signage band where documented (lettering not modelled).

5. Fix (judge 3.50 HELD, footprint 2.5, largest: footprint 29.3 m away too small for 100x72.5 ft store, identity/scale unverified): form/features sharpened within footprint only -- ell as distinct lower parapet-capped volume with own openings/door, central inset double doors in recess frame with transoms over all three entrances, larger storefront glass, cornice-capped stepped false-front pediments, concrete pilaster/panel joints and foundation band, rough porch posts, balcony side rails. Caveat (honest): identity/footprint still unverified -- chosen footprint is 29.3 m from the NRHP point, smaller than documented 100x72.5 ft + 29x33 ft ell, nearest candidate rejected on size; compression remains, rematch/identity check still owed.

Heights eave 6.8 m / total 8.2 m from nomination
stories/dimensions and photo proportion. Palette wall [0.78, 0.74, 0.68, 1], roof
[0.32, 0.3, 0.28, 1], accent [0.35, 0.24, 0.18, 1], texture stucco — from documented
materials, not generic tan. Gaps/inference flagged in held_reason and match
decision; unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 98001215

Scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: chosen footprint 29.3 m away is still too small for the documented 100x72.5 ft L-shaped store, so identity and scale are unverified
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Judge did not sculpt this building. Evidence: nomination Text Section 7 / README evidence summary and Photos PDF page image from cache-az5-3, compared with a fresh render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt geometry/opening placement. Front elevations on the far side of the isometric render were verified from geometry, not penalised for viewpoint.

Critique: Boomtown false-front with two flat-topped pediments, three front entrances with central double door, upper window row, front porch roof on posts and balcony all match evidence; concrete/stucco palette plausible. Ell and main block are compressed.

Regression/detail check: False-front pediments/balcony are evidence-based silhouette details, windows regular, no invented chimney/dormer/signage. Footprint compression, not decoration, holds it.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: chosen footprint 29.3 m away is too small for the documented 100x72.5 ft L-shaped store, so identity and scale remain unverified
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Within-footprint sharpening only: distinct lower ell with own openings/door, central inset double doors in recess frame, transoms over three entrances, larger storefront glass, cornice-capped stepped false-front pediments, pilaster/panel joints, foundation band, rough porch posts and balcony side rails match Section 7/photos in kind (front on far side of isometric render, verified from geometry/prior elevation). Concrete/stucco palette from README.

Regression/detail check: No regression: pediments/balcony evidence-based, windows regular, no invented chimney/dormer/signage lettering. Compression and unverified identity, not decoration, hold it.
