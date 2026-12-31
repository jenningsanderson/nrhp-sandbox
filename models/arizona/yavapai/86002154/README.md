---
nrhp_ref: '86002154'
name: Smelter Machine Shop
state: arizona
county: yavapai
city: Cottonwood
address: 360 S. Sixth St.
gers_id: 3bef767f-a8fc-4ec2-9a21-79648ba8c5f7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0236382
lat: 34.7332495
eave_height_m: 5.4
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002154
sculpt: sculpt.py
anchor:
  lon: -112.0236382
  lat: 34.7332495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004db1b49d80015cc0494d1652d95d414047c3ceb980015cc0d6c743dfdd5d4140af5e454687015cc0d6c743dfdd5d41400e677e3587015cc01a9b6736d95d41404db1b49d80015cc0494d1652d95d4140
  bbox:
  - -112.0238815
  - 34.7331913
  - -112.0234751
  - 34.7333335
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002154 — Smelter Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident-ish 3.1m; footprint 570m2 too-big vs 228m2 documented shop.

## Evidence (Section 7 read; Photos PDF viewed)

1917 Smelter Machine Shop, industrial 1.5 stories 70x35ft form, monitor roof tin sheathing, projecting eaves, patterned brick, 1/1 double-hung concrete lintel/sill, off-center wood entry, 6 metal sliding doors on sides, tin canopy over office entrance, faded UVX emblem/name. West 3/4 photo viewed showing monitor clerestory + sliding doors. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `3bef767f-a8fc-4ec2-9a21-79648ba8c5f7` v2, score 36.9, dist 3.1 m,
area 570.1 m², sources OpenStreetMap, Microsoft ML Buildings. score36.9 dist3.1m margin10.3, 570m2.
Identity: identity confident-ish: score36.9 dist3.1m; footprint larger than 70x35ft form (later/merged industrial mass).
Anchor = footprint ring vertex-mean (-112.0236382, 34.7332495), never the NRHP point [-112.02364287799998, 34.73316529700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0.6°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.55, 0.32, 0.24, 1] / roof [0.55, 0.58, 0.6, 1] / accent [0.88, 0.84, 0.76, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 5.4 m / total 8.8 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): shrunk to documented 70x35ft shop centred in merged footprint, monitor clerestory retained with smaller lights, six sliding doors, tin canopy, emblem band.

## Judge reviews

# Independent judge — 86002154 Smelter Machine Shop

Scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: 570 m2 footprint/model (~37x16 m) is far larger than documented 70x35 ft (228 m2) shop, likely later/merged industrial mass
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: Monitor roof with clerestory windows, tin roof/canopy, patterned-brick palette, off-centre entry, six sliding-door openings (3/side in code), regular 1/1-type windows and faded emblem/name band match west photo/text. Monitor glazing is oversized/regular and sliding-door rhythm is generic at this scale.

Regression/detail check: Stage1->3 adds sign band/trim with regular openings; no window-shape regression. Silhouette monitor is correct in kind; fix footprint scale/merged mass first.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: 570 m2 merged/later industrial footprint is far larger than the documented 70x35 ft shop, so placement within it is inferred
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Shrunk to documented 70x35 ft shop centred in footprint (38.1x18.5 m to 22.2x13.2 m bbox); monitor clerestory with smaller lights, six sliding doors, tin canopy and emblem band match Section 7/west photo. Patterned-brick/tin palette from README. Monitor still dominates and canopy posts dangle in render.

Regression/detail check: No regression: scale corrected, monitor silhouette correct in kind, openings regular, emblem band without invented lettering. Footprint merged-mass cap holds it.
