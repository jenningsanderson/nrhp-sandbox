---
nrhp_ref: '95000029'
name: Randall Tire Company
state: oklahoma
county: craig
city: Vinita
address: 237 S. Wilson St.
gers_id: 67c8f9f5-f4d2-4155-9b2f-26bbe3cd19eb
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged L footprint, Randall portion modelled
  in west part of north arm; awaiting independent judge'
lon: -95.15210248
lat: 36.64209933
eave_height_m: 4.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000029
sculpt: sculpt.py
anchor:
  lon: -95.15210248
  lat: 36.64209933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009e037058bfc957c001f9122a385242404a479451c0c957c04b896e0734524240c461c499bac957c02fc4ea8f30524240460c9645bcc957c0e5cef17629524240ad95bf31bac957c0a46fd234285242404907358db7c957c0a4d46f70335242409e037058bfc957c001f9122a38524240
  bbox:
  - -95.1523632
  - 36.641852
  - -95.1518281
  - 36.642339
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged L footprint, Randall portion
    modelled in west part of north arm; awaiting independent judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000029 — Randall Tire Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Stage 5 (fix round): Randall block articulated from merged arms (joint pilaster, lower arm caps), rock-crested curvilinear parapet, pivot mullion grids, dark garage/concrete lintel, quoins, stone bands (merged held unchanged); addressing the independent judge's largest discrepancy. Prior HELD scores in JUDGE.md unchanged; no new scores claimed.
Status held: awaiting independent re-judge after stage-5 fix; prior verdict/scores in JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

One-story native sandstone (irregular uncut stone, beaded mortar) flat-roof tire store/garage, curvilinear parapet crested with sandstone rocks, storefront entry flanked by steel pivot 24-light windows, garage opening with concrete lintel + overhead door, concrete lintels/sills, brick quoins, attached one-story concrete-block building south. Photos 1-2 viewed (looking NE).

## Match decision

Chosen 67c8f9f5 score26.9 dist13.1m area987.1m2 L-shaped merged commercial footprint (north arm 45.4m, east arm 40.5m); no separable Randall footprint. Randall stone block modelled in west ~24m of north arm facing SW (-v), remainder as lower attached massing; footprintProblem merged, identity_held.
Chosen GERS `67c8f9f5-f4d2-4155-9b2f-26bbe3cd19eb` v4, score 26.9, dist 13.1 m,
area 987.1 m², Overture height None, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-95.15210248, 36.64209933), never the NRHP point
(-95.15225888499998, 36.641864990000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -26.3..19.2 m at -21°, v -22.0..18.6 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.
5. Judge fix (stage 5): Randall block articulated from merged arms (joint pilaster, lower arm caps), rock-crested curvilinear parapet, pivot mullion grids, dark garage/concrete lintel, quoins, stone bands (merged held unchanged).

Heights eave 4.6 m / total 5.6 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 95000029 Randall Tire Company
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/3/2.5/2.5/2 = 2.50
Verdict: HELD
Largest discrepancy: merged 987 m2 L footprint: Randall stone block is only west part of north arm, remainder modelled as low attached massing, so plan/scale far exceed the one-story store.
footprintProblem: merged
Critique: Storefront/garage openings and parapet coded in the west block, but curvilinear rock-crested parapet, 24-light pivot windows, brick quoins and native sandstone do not read; east/south arms are blank slabs.
Regression/detail check: Openings in modelled block regular; no spurious chimney/dormers, but blank merged arms are a regression in legibility.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged L footprint unchanged; Randall block articulated but plan still exceeds one-story store.
footprintProblem: merged
