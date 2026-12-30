---
nrhp_ref: 84002080
name: McCarthy-Platt House
state: nevada
county: washoe
city: Reno
address: 1000 Plumas St.
gers_id: 830d809f-0e4f-432a-9a0a-a25ec4e3fc30
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81235976666666
lat: 39.514973616666666
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002080
anchor:
  lon: -119.81235976666666
  lat: 39.514973616666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000009ccafd69fef35dc077c883e3e8c14340c5ed8623fef35dc04111e6d1e8c143401f39888cfdf35dc08f0a52dfe8c143406c1beb87fdf35dc06b065d67e8c143406dab5967fcf35dc006f93482e8c1434020c9f66bfcf35dc0953d53f9e8c14340f635dc91fbf35dc08933750de9c14340e4260fb0fbf35dc00aaafc21ecc14340026b3068fcf35dc069b23511ecc14340b488cd6cfcf35dc0b735d88aecc1434067d1e05bfdf35dc099c00875ecc1434013d38558fdf35dc022ecca1decc143407ef9090cfef35dc081f4030decc14340fb8d1b23fef35dc081221631ecc143407e552e54fef35dc03a5cab3decc14340849f3880fef35dc063ad461becc1434036d4de96fef35dc04c0f54d7ebc14340c577bd8ffef35dc0f9b4d48bebc14340662a696afef35dc099507754ebc1434096ae0562fef35dc0b27ed877eac143401f7b0789fef35dc0410bae5eeac143404e44bfb6fef35dc076381504eac143407edf64c0fef35dc0fa30d692e9c1434084cd4aa4fef35dc0b8e52329e9c143409ccafd69fef35dc077c883e3e8c14340
  bbox:
  - -119.8124238
  - 39.5149049
  - -119.8122296
  - 39.5150312
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002080 — McCarthy-Platt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

One-and-half-story Colonial Revival (1925 DeLongchamps remodel), first story rough-cut stone, second round/square shingles, semi-circular portico four Tuscan columns conical roof, small rounded corner turret conical roof, four gables Palladian windows, rear shed addition (Section 7; photo looking east).

Cache: `cache-tranche2-5b/84002080-Text.pdf`, `84002080-Photos.pdf`, `84002080-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

REASSIGNED/marginal: top candidate 'The Plumas House' 182 m2, name-sim 0.67, 25.9 m (just over 25 m, score 30.8); nearer 22.1 m candidate rejected as unnamed/larger. Flagged threshold-marginal, anchor unverified. Anchor = footprint ring vertex-mean (-119.8123598, 39.5149736),
never the NRHP point. Footprint 182 m2, score 30.8, dist 25.9 m,
Overture name 'The Plumas House', sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 1 floor(s),
   rect openings, features ['porch_round', 'turret_small', 'dormers3'].
3. Materials/refinement: palette/texture (stone), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height None checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Removed solid drum, conical portico roof over columns, rescaled to 10.9x11.2 m, stone first-story band, Palladian arched gable windows. Match remains flagged marginal.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 84002080 McCarthy-Platt House

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/84002080-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.0/2.0 = 2.50
Verdict: HELD
Largest discrepancy: Solid cylindrical drum blocks the semi-circular portico; main block 14.0x16.5 m oversized for 181 m2 footprint, stone/shingle story split and Palladian windows do not read; match is threshold-marginal reassignment.
footprintProblem: unsure-match

## Assessment
Turret with conical roof and dormers are present, but the identity feature (open portico, four Tuscan columns, conical roof) is modelled as a solid drum.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Removed solid drum, conical portico roof over columns, rescaled to 10.9x11.2 m, stone first-story band, Palladian arched gable windows. Match remains flagged marginal.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Removed solid drum, conical portico roof over columns, rescaled to 10.9x11.2 m, stone first-story band, Palladian arched gable windows. Match remains flagged marginal.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

