---
nrhp_ref: '95000178'
name: Marion County Courthouse and Jail
state: mississippi
county: marion
city: Columbia
address: Courthouse Sq.
gers_id: d3e909c8-aa82-49c2-8deb-67934c25262c
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.8352475
lat: 31.2507546
eave_height_m: 10.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000178
sculpt: sculpt.py
anchor:
  lon: -89.8352475
  lat: 31.2507546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001600000060da8184727556c0247ec51a2e403f40cbd58f4d727556c036d5496c2d403f40ae635c71717556c0402fdcb930403f40d85537cd717556c06f230ad231403f40a2b5a2cd717556c0efe9454838403f406da2e073717556c0d1402c9b39403f40c5e7a969727556c0b7c4db943c403f405a1aaec4727556c0826f9a3e3b403f40acde86bd757556c09adf7a5e3b403f406aa7412c767556c0f3ae7ac03c403f4064cdc820777556c0066e934039403f40114537b1767556c05aa038db37403f402e8cf4a2767556c064bd079e31403f40058074fb767556c0114f1b7a30403f406a90381a767556c06c5ed5592d403f409f831db5787556c007f5882c2d403f40332ceba3787556c0b862354c23403f40ed269ded767556c023d1706f23403f409f443af2767556c0feee1d3526403f40d164b5af727556c04c44ae8a26403f40f5de73bb727556c0b95741672d403f4060da8184727556c0247ec51a2e403f40
  bbox:
  - -89.8354924
  - 31.2505386
  - -89.835049
  - 31.250927
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 60ea0aee-f6e9-49e4-a44f-a7582ef0252f
  judge_agent: 971fcd15-1400-4d33-8ab3-f410b13b5b2a
  fix_agent: 1a78643c-29fe-4844-896e-a7d66cc4d6eb
  rejudge_agent: 31b52b17-f9a3-48c0-95a6-f7add1207046
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000178 — Marion County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (= candidate, materials/refinement);
`rounds/render.png` rendered for sculptor check.
Status held: stage-5 fix done, awaiting independent re-judge; footprint includes additions, jail not modeled. Judge scores/verdict in JUDGE.md (HELD).

## Evidence

1905 Classical Revival courthouse (P.H. Weathers), 2-story stone-veneered brick, essentially square with slightly projecting corner pavilions, green ceramic tile roof, Baroque dome on octagonal drum with paired Corinthian columns at drum corners, open lantern, clock faces N/S/E/W; bilaterally symmetrical, pedimented distyle-in-antis portico each of 4 facades (S infilled, pediment retained; N main entrance, lettering not modeled); entablature with dentils/lion-head medallions; 1/1 windows stone hoods 1st, stringcourse 2nd, rusticated base; 1945-46 south wing + 1960s/70s west addition flagged; 1938-39 jail separate building behind, not modeled. Text+Photos PDF read/viewed.

## Match decision

d3e909c8 score 74.2, 1.9 m, named 'Marion County Courthouse'; outline 42.2x42.9 m includes south/west additions, historic square block + dome modeled, jail excluded, anchor unverified. Chosen GERS `d3e909c8-aa82-49c2-8deb-67934c25262c` v3 (Overture 2026-12-16.0,
sources ['OpenStreetMap', 'Microsoft ML Buildings'], footprint area 1138 m2). Anchor is the
footprint ring vertex-mean (-89.8352475, 31.2507546),
verified: false.

## Model

Frame u 30 m at 0 deg, v depth 30 m, principal facade
at +v. Eave 10.0 m, total 13.0 m from nomination description
and photo proportion (Overture ML height not used). Palette wall [0.82, 0.78, 0.7, 1],
roof [0.3, 0.48, 0.42, 1], accent [0.9, 0.87, 0.8, 1], texture stone.
Lettering/signage not modeled. Gaps and inference are flagged in the held
reason and match decision above; uncertainty is labeled, not smoothed.

## Stage 5 fix round

Independent judge (stage-4 gate) scored this HELD; largest discrepancy and fixes are in `JUDGE.md`. Stage 5 addresses it: proportions corrected: square block shrunk, green tile roof reduced/steepened, octagonal drum with paired Corinthian corner columns, bell-profile Baroque dome, open lantern, clock faces on drum; four pedimented distyle-in-antis porticos, entablature/dentils, stringcourse, rusticated base; south/west additions distinct and lower; jail excluded; openings dark-glazed. Regression/detail pass: window/bay rhythm kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. `candidate.gltf` == `rounds/stage-5.gltf` (hash-verified); `rounds/render.png` re-rendered. Still HELD awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — 95000178 Marion County Courthouse and Jail (Marion County, Mississippi)

Judge: independent of sculptor (sculptor_agent 60ea0aee-f6e9-49e4-a44f-a7582ef0252f); did not sculpt.
Method: Sec.7/nomination text + NPS photos in nps-cache/tranche5-work (photos not digitized where noted), candidate.gltf rendered at azimuths 45/135/225/315 and compared; stage-1/2/3 regression + detail pass. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 2.5/2.5/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: CRITICAL proportions: huge green hip roof slab dwarfs 2-story stone block, dome is tiny with floating clock wheels, portico pediments are small hip roofs on thin columns. Photo: square block, corner pavilions, Baroque dome on octagonal drum, pedimented distyle-in-antis portico each facade. Jail correctly excluded; additions merged in footprint.
footprintProblem: too-big

## Fixes required
1. Shrink roof to green tile roof over square block; build octagonal drum, paired Corinthian corner columns, Baroque dome, open lantern, clock faces.
2. Four pedimented porticos, entablature/dentils, 1/1 windows with stone hoods/stringcourse, rusticated base; separate S/W additions.

## Regression / detail pass
Window rhythm not legible under roof slab. Stage tris 160/1456/2392, candidate=stage-3; added complexity does not fix silhouette.

## Independent re-judge — stage 5

Re-judge: independent, did not sculpt/judge/fix this model. Method: SKILL-main.md rubric (massing/roof, openings/bays, features, materials/color, footprint fit); README evidence + Sec.7/nomination text and NPS photos in nps-cache (not-digitized/text-embedded noted in README), stage-5 candidate rendered at azimuths 45/135/225/315 vs stage-3 az45 for regression/detail pass; painter-sort diagonal/X artefacts and untextured render walls not penalised, materials judged from palette/texture. candidate.gltf == rounds/stage-5.gltf (hash-verified in judge sheets). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint includes S/W additions capping fit (jail correctly excluded); octagonal drum, paired drum columns, bell dome, lantern and clock faces now present, but green tile roof still dwarfs the square block and portico pediments read as cream hip roofs.
footprintProblem: too-big

Regression / detail pass: No regression: window/stringcourse rhythm more legible than stage 3; added dome/portico complexity evidenced.
