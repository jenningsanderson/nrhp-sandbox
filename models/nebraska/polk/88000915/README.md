---
nrhp_ref: '88000915'
name: Wilson, Victor E., House
state: nebraska
county: polk
city: Stromsburg
address: 518 Main St.
gers_id: 722390db-8508-411e-b55c-e648ca3fd8a6
overture_version: 1
status: finished
held_reason: null
lon: -97.5987453
lat: 41.1159711
eave_height_m: 5.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000915
sculpt: sculpt.py
anchor:
  lon: -97.5987453
  lat: 41.1159711
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009620c8e64f6658c0f6622827da8e444088f0d4c8536658c0f6622827da8e444088f0d4c8536658c004650921d68e44409620c8e64f6658c004650921d68e44409620c8e64f6658c0f6622827da8e4440
  bbox:
  - -97.5988638
  - 41.1159097
  - -97.5986268
  - 41.1160325
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 43eb630e-a45b-4171-8ae2-4ed56d41ab99
  judge_agent: 9aef2fda-54e7-4574-ad8b-9eb0b5d1b088
  fix_agent: 18e3edde-d8ba-47a2-a419-e3ea0a8da74e
  rejudge_agent: 5ee91ae2-8fae-4495-858c-6e7d3881fd33
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000915 — Wilson, Victor E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

Section 7 + Photos 1-2 viewed (S+ east/front facades; east entry detail). 1906-07 two-story Shingle Style frame house, 100% shingle sided, main axis east-west with parlor wing to south near front, large porch/terrace across front (east) with narrower portion across parlor, second floor overhangs front porch, approximately 12/12 pitch, double-hung windows mostly 9/1 (some 12/1, 6/1), diamond-shaped single-sash gable windows, stile-and-rail front door with 3 small lights + bracketed pediment, concrete-block foundation (shingles to grade at SW corner), balcony over rear porch.

## Match decision

Chosen GERS `722390db-8508-411e-b55c-e648ca3fd8a6` v1, score 90.0, dist 0.0 m,
area 271.3 m², sources OpenStreetMap. Score 90.0 point-in-footprint, margin 64.8; 19.9x13.6m rectangle encompasses main block + south parlor wing + east porch terrace. Identity confident.
Anchor = footprint ring vertex-mean (-97.59874530, 41.11597110), never the NRHP point
(-97.59878566799995, 41.11593614000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.9×13.6 m frame (u at 0.0°),
   roof/massing per nomination and photos (see sculpt.py docstring).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/canopy/signage/chimneys/steps
   as documented; lettering not modelled.
5. Fix round (judge HELD 3.40): invented columned shed-roof porch removed -- open terrace with shingled parapet (+returns) under bracketed second-floor overhang slab; east upper windows 4->3 (Photo 1); true diamond gable windows (were discs); shingle-course texture (was clapboard; 100% shingle siding documented); unevidenced chimney removed; documented rear balcony added at west (placement inferred). Regression: massing/footprint unchanged.

Heights eave 5.8 m / total 10.6 m. Eave 5.8m/ridge 10.6m from documented ~12/12 pitch over main depth + photo proportion; no Overture height.
Palette wall [0.55, 0.47, 0.38], roof [0.34, 0.31, 0.29], accent [0.2, 0.18, 0.16],
texture stone (shingle-course approximation for documented 100% shingle siding), from evidence above. Gaps/inference are flagged in
held_reason, evidence and match decision; unseen elevations follow the
documented rhythm.

## Judge reviews

# Judge — 88000915 Wilson, Victor E., House (independent judge ne1-4, did not sculpt)

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Model adds a columned shed-roof porch across the whole east front, whereas the photos/Section 7 show an open porch/terrace with shingled parapet under the overhanging second floor — no porch roof or column row.
footprintProblem: none

Evidence checked: nomination Section 7 text and Photos 1-2 in cache-ne1-4 (south+east facades; east entry detail), candidate render, sculpt.py/README.
Critique: Massing is the strength — east-west main block with steep (~12/12) gable, south parlor wing near the front with its own gable, diamond gable windows attempted (as discs, not diamonds), bracketed door pediment, concrete-block foundation band. Deductions: invented porch roof/columns contradict the terrace evidence and hide the documented second-floor overhang; east upper floor has four windows against three in Photo 1; texture is clapboard for a house documented as 100% shingle-sided; a chimney is modelled without evidence in the cited photos/text; rear balcony omitted. Window regularity is otherwise clean, no irregular overlapping openings; silhouette check: diamond windows present in spirit, no invented dormers/signage, chimney is the questionable silhouette addition. Match itself is confident (point-in-footprint, margin 64.8); the rectangle legitimately encompasses main block, parlor wing and terrace. Fix: remove porch roof/columns, keep terrace parapet and overhang, correct east bay count and shingle texture.

## Re-judge (independent, did not sculpt/fix; stage-5 candidate = stage-5.gltf)
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: Shingle siding is only approximated (stone-course texture, brownish palette unverifiable from B&W photos) and rear balcony placement is inferred.
footprintProblem: none
Critique: Stage-5 removes the invented columned shed-roof porch: open east terrace with shingled parapet/returns under bracketed second-floor overhang now matches Photos 1-2/Section 7; east upper windows corrected 4->3, true diamond gable windows replace discs, unevidenced chimney removed, documented rear balcony added. Steep main gable + south parlor wing, bracketed door pediment and foundation band retained. Regression check vs stage-3: no complexity without evidence, openings regular/no overlap, silhouette clean (diamonds present, no invented dormers/signage/chimney). Confident point-in-footprint match.
