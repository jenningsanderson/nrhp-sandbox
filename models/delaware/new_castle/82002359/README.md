---
nrhp_ref: '82002359'
name: Vernacular Frame House
state: delaware
county: new_castle
city: St. Georges
address: Delaware St.
gers_id: fa3b0031-2810-4239-9e6c-575dcdcda868
overture_version: 1
status: held
lon: -75.64815067142857
lat: 39.556714671428566
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002359
anchor:
  lon: -75.64815067142857
  lat: 39.556714671428566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006d97ec8e7be952c048669a5544c74340c0eecfa07ce952c09c3c1ba842c7434002caf0e97be952c0c146489341c743402cbf677f7be952c07333373a42c743402d38cd4c7ae952c0f15a536a40c743407a4bdea579e952c0ea97e37041c743406d97ec8e7be952c048669a5544c74340
  bbox:
  - -75.6482317
  - 39.5566533
  - -75.6480498
  - 39.5567729
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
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
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002359 — Vernacular Frame House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

two-story, two-bay frame structure gabled roof, enclosed one-bay front porch; main entrance off-center northern side facade flanked south by one 6/6 window; second floor two windows above entrance/first window, plain lintel louvered shutters; attic window north end 6/6 pointed arch; interior end chimney south side (Text p.29). Owner Ethel S. Roy = Overture name Ethel S. Roy House, point-in-footprint. Photos p.1 facade white clapboard/metal roof/enclosed porch/dark shutters, p.3 north gable pointed attic window + rear wing left with chimney. Rear wing is footprint west block, not described in text, labelled inferred.

Identity confidence: confident — top candidate chosen (score 90.0, dist 0.0 m, area 85.0 m2, Overture name 'Ethel S. Roy House', evidence ['point-in-footprint', 'dist 0.0m'], Overture height None). NRHP point [-75.64810658199997, 39.556687974000056] (never the anchor). Anchor = footprint ring vertex-mean (-75.64815067142857, 39.556714671428566), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim, chimneys/dormers/porch as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.6 m. Main eave 5.6/ridge 8.2, rear wing eave 4.6/ridge 6.9 from Photos pp.1,3; no Overture height. Total 8.6 = chimney.
Unseen elevations follow the documented bay rhythm; inferred splits are labelled in the sculpt.py docstring.

## Stage 5 fix (NF17)
Judge largest discrepancy addressed: enclosed porch shrunk from spanning both facade bays (u 2.2-6.2, three glazed lights) to the one entrance bay only (u 1.4-3.9, two glazed lights, side door + steps moved to u=3.9), exposing the south ground-floor window and facade per nomination/Photo 1. Regression check: main block, rear wing, upper windows/shutters and attic light unchanged; no new complexity. Rendered with pipeline/render_gltf_png.py and viewed: porch is now a small one-bay enclosure at the entrance. candidate.gltf == rounds/stage-5.gltf (cmp). Still HELD pending re-judge.

## Judge reviews

# Judge review — 82002359 Vernacular Frame House (NJ18, separate critical judge, did not sculpt)

Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Enclosed porch spans both facade bays with three regular glazed lights, whereas the nomination and Photo 1 show a one-bay enclosed porch.
footprintProblem: merged

Separate critical judge NJ18, did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ18/ and compared with nomination text/photos in cache-NC20 and README/sculpt.py. Renderer ignores wall baseColorTexture (wall material has texture, no baseColorFactor, so it paints walls default tan); materials scored from sculpt.py WALL/ROOF/ACCENT palette + TEXTURE and glTF roof/trim/accent baseColorFactors. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Identity confidence: confident — point-in-footprint and Overture name 'Ethel S. Roy House' matches the owner named in the nomination. Massing 3.5: two-story two-bay gabled main block plus lower rear wing (footprint west block, Photo 3) present, but the undocumented rear wing is as deep as the main block and competes with it. Openings 3.0: two upper facade windows over door/window and pointed-arch north attic window correct, yet ground facade is hidden behind the oversized porch and side/rear windows are invented regular rhythms. Features 3.5: enclosed porch, louvered upper shutters, pointed attic light and end chimney present; porch scale is wrong (see largest discrepancy). Materials 3.5: WALL [0.90,0.88,0.82] clapboard texture and grey metal roof [0.58,0.60,0.62] match photos, but chimneys use near-black accent instead of brick. Footprint 3.0: plain 85.0 m2 rectangle merging main block, rear wing and porch with inferred splits; fit is plausible but capped.

## Re-judge — 82002359 (NR14, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Undocumented rear wing as deep as the main block competes with it, on a plain merged rectangle with inferred main/wing/porch splits.
footprintProblem: merged

Stage-5 candidate (== rounds/stage-5.gltf, cmp verified) rendered with pipeline/render_gltf_png.py into judge-scratch-NR14/ and compared with cache-NC20 nomination Photos 1 and 3/text and the prior JUDGE.md; renderer ignores wall texture, so materials scored from sculpt palette WALL [0.90,0.88,0.82] clapboard / ROOF [0.58,0.60,0.62] / accent [0.15,0.16,0.18]. Fix verified, no regression: enclosed porch shrunk to the one entrance bay (u 1.4-3.9, two glazed lights, side door/steps at u=3.9), exposing the south ground-floor window and facade per nomination/Photo 1; main block, rear wing, upper windows/shutters and pointed attic light unchanged. Identity confident: point-in-footprint, Overture name 'Ethel S. Roy House' matches the owner named in the nomination. Massing 3.5: two-story two-bay gabled main block plus lower rear wing (Photo 3), but the wing's depth/scale is inferred. Openings 3.5: upper facade pair over door/window, exposed ground window and pointed-arch north attic window correct; side/rear rhythms invented. Features 3.5: one-bay enclosed porch, louvered shutters, attic light and end chimney present. Materials 3.5: near-white clapboard and grey metal roof match photos, dark shutters correct, but chimneys use near-black accent instead of brick. Footprint 3.0: merged 85.0 m2 rectangle, splits plausible but capped. Mean 3.4 < 3.5: HELD despite the porch fix landing.
