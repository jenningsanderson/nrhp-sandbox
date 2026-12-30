---
nrhp_ref: 84002079
name: Giraud, Joseph, House
state: nevada
county: washoe
city: Reno
address: 442 Flint St.
gers_id: edd211ff-bf31-4b83-8c04-215442391c94
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81454284166666
lat: 39.520382325
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002079
anchor:
  lon: -119.81454284166666
  lat: 39.520382325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000a37ac6191ef45dc003441c469cc243408bc22e8a1ef45dc05b83adc89ec24340f59d5f9420f45dc032f092ee9dc243409cb11ead20f45dc085a636829ec2434066c6360422f45dc0f73306e79dc24340fb57fbe021f45dc09240834d9dc2434071885d8022f45dc07aa290099dc2434071b66fa422f45dc0036cf6f69dc243402f3773a323f45dc02c616d8c9dc24340cacd267623f45dc03957de9f9cc243408e6dbeb623f45dc009a52f849cc2434023168ca523f45dc0d4916d2a9cc24340173ac0dd23f45dc051e1630b9cc24340417452a923f45dc028f224e99ac243408f119a6e23f45dc099654f029bc24340e26eb5f322f45dc035eecd6f98c2434030e186ce21f45dc03bab05f698c24340b3637ec921f45dc064fca0d398c2434084132c6920f45dc0c9ef236d99c2434061b0766f20f45dc0469b3e9699c24340b45549641ff45dc028deb7109ac243401abf95911ff45dc022776c5f9bc2434056c675421ef45dc08c6fdeee9bc24340d95f764f1ef45dc02790c82d9cc24340a37ac6191ef45dc003441c469cc24340
  bbox:
  - -119.8146891
  - 39.520277
  - -119.8143372
  - 39.5204707
publishable: false
footprint_problem: too-big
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
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002079 — Giraud, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1914 two-and-half-story rectangular English-bond red brick Colonial/Georgian Revival, stone foundation, shallow hipped roof molded boxed cornice/dentil/frieze, porches three sides: west main portico paired Tuscan columns flat roof, north porte-cochere square post+Tuscan columns (Section 7; photo southwest elevation).

Cache: `cache-tranche2-5b/84002079-Text.pdf`, `84002079-Photos.pdf`, `84002079-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 404 m2 incl porches. Anchor = footprint ring vertex-mean (-119.8145428, 39.5203823),
never the NRHP point. Footprint 404 m2, score 90.0, dist 0.0 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 4 front bays, 4 side/rear bays, 2 floor(s),
   rect openings, features ['portico4', 'porch_side', 'bands', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 7.4 m, total 9.8 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.174272060394287 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled plan to 16.5x13.6 m, paired end columns (six total), south dormers, brick chimney, two-story east kitchen wing with hip roof.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 84002079 Giraud, Joseph, House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/84002079-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Main block 19.4x28.4 m fills footprint bbox with reversed aspect; south porch has 4 not 6 Tuscan columns, no dormers/chimney/kitchen wing, windows sparse on a slab.
footprintProblem: too-big

## Assessment
Brick hip-roof Colonial Revival massing and portico are present, but plan proportions contradict the photo (long front, shallower depth) and Section 7 porch/dormer details are missing.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled plan to 16.5x13.6 m, paired end columns (six total), south dormers, brick chimney, two-story east kitchen wing with hip roof.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled plan to 16.5x13.6 m, paired end columns (six total), south dormers, brick chimney, two-story east kitchen wing with hip roof.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

