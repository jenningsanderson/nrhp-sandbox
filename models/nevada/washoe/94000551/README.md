---
nrhp_ref: 94000551
name: Cal-Vada Lodge Hotel
state: nevada
county: washoe
city: Crystal Bay
address: Jct. of Stateline Rd. and NV 28
gers_id: cdd45a09-03fa-45e6-8225-e500c3c0a550
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -120.00529395000001
lat: 39.2272196
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000551
anchor:
  lon: -120.00529395000001
  lat: 39.2272196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000009e3d3cf056005ec0419f234d179d43409e57e13b56005ec02ecc9df4199d4340d96cf65157005ec004334ba71a9d43404a6a57d757005ec09a6e23af189d434026a8e15b58005ec05204dd03199d4340af9f596d59005ec0cc46e7fc149d434085c7235d58005ec0de9d6b4e149d4340f11e566e58005ec019fed30d149d43406e9ffaac57005ec0797cd690139d434098d98c7857005ec0195af855149d43408c48145a56005ec0c675429e139d434021f1e14856005ec08b15dade139d434045ca60d655005ec0613a0895139d4340275591c055005ec05b913de7139d4340bcb8437955005ec061681ab9139d43408701a66755005ec04f875ffb139d43400a568b3e55005ec0b49487e0139d4340b1df13eb54005ec04ff7f01b159d43404bcf4fcc55005ec04eaf39ac159d43403f694d9855005ec05acd8470169d43409e3d3cf056005ec0419f234d179d4340
  bbox:
  - -120.0054582
  - 39.2271596
  - -120.005183
  - 39.2273759
publishable: false
footprint_problem: merged-footprint
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000551 — Cal-Vada Lodge Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1935 two-and-half-story Bungalow lodge hotel ~35x45 ft projections all sides, log skirting foundation, wide clapboard first floor staggered wood shingles above, multi-light/1 double-hung, clipped gable roofs wood shingles exposed rafters/brackets knee braces, shed porch roofs, central two-story projection each elevation, front open porch/balconies (Section 7; photo front/side).

Cache: `cache-tranche2-5b/94000551-Text.pdf`, `94000551-Photos.pdf`, `94000551-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 90, point-in, 295 m2 'Crystal Bay Casino Border House' vs documented ~146 m2 + projections; merged/addition footprint, model lodge portion, anchor unverified. Anchor = footprint ring vertex-mean (-120.0052940, 39.2272196),
never the NRHP point. Footprint 295 m2, score 90.0, dist 0.0 m,
Overture name 'Crystal Bay Casino Border House', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 3 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['porch', 'balcony', 'dormers2', 'chimney'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.8 m, total 10.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.529601097106934 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to documented 10.6x13.5 m, log skirting band, central front projection, clipped-gable dormer. Merged flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 94000551 Cal-Vada Lodge Hotel

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/94000551-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/3.0/3.5/2.0 = 2.70
Verdict: HELD
Largest discrepancy: Lodge modelled 18.2x16.4 m vs documented ~35x45 ft; log skirting, central two-story projection and clipped gables do not read, chimney oversized.
footprintProblem: merged-footprint

## Assessment
Bungalow lodge massing, porch/balcony and dormers are present at merged-footprint scale.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to documented 10.6x13.5 m, log skirting band, central front projection, clipped-gable dormer. Merged flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to documented 10.6x13.5 m, log skirting band, central front projection, clipped-gable dormer. Merged flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

