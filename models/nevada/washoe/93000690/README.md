---
nrhp_ref: 93000690
name: Veteran's Memorial School
state: nevada
county: washoe
city: Reno
address: 1200 Locust St.
gers_id: e598976f-004f-492c-aeb2-ea1205ec09a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.79899625
lat: 39.513417149999995
eave_height_m: 4.4
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000690.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000690.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000690
anchor:
  lon: -119.79899625
  lat: 39.513417149999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b212f3ac24f35dc0123356f6b8c14340113235ae24f35dc073ff475cb6c14340849d62d520f35dc08b411658b6c14340257e20d420f35dc02a7524f2b8c14340b212f3ac24f35dc0123356f6b8c14340
  bbox:
  - -119.7991138
  - 39.5133772
  - -119.7988787
  - 39.5134571
publishable: false
footprint_problem: fragmented-footprint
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

# 93000690 — Veteran's Memorial School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1949 one-story L-shaped concrete Art Deco/Moderne school, long elevations recessed panels/piers, parapet varying height flat roof, curved canopy over two rounded glass-block piers flanking paired double doors transoms, multi-light steel windows asymmetrical assorted sizes, south+east classroom wings, 1958 annexes non-contributing not modelled (Section 7; photo west entrance).

Cache: `cache-tranche2-5b/93000690-Text.pdf`, `93000690-Photos.pdf`, `93000690-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance 8.8 m but footprint fragmented (178 m2 entrance bar; 527/518 m2 adjacent candidates are other wings/annexes); model L-school rooted on top footprint extended to documented L, footprintProblem fragmented-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.7989963, 39.5134171),
never the NRHP point. Footprint 178 m2, score 31.2, dist 8.8 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 5 side/rear bays, 1 floor(s),
   rect openings, features ['parapet', 'canopy', 'sign_band'].
3. Materials/refinement: palette/texture (stucco), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.4 m, total 5.2 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 2.7978339195251465 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled depth to 21.8 m overall, east wing widened to 6.6 m, recessed-panel piers and higher parapet run. Fragmented flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 93000690 Veteran's Memorial School

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/93000690-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/3.0/3.5/2.0 = 2.70
Verdict: HELD
Largest discrepancy: L wings extend 30.3 m over a fragmented 178 m2 entrance-bar footprint; east wing only 5.6 m wide, recessed panels/piers and varying parapet do not read.
footprintProblem: fragmented-footprint

## Assessment
One-story L plan, flat parapet roof, canopy and glass-block piers are present, but wing proportions contradict the documented L.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled depth to 21.8 m overall, east wing widened to 6.6 m, recessed-panel piers and higher parapet run. Fragmented flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled depth to 21.8 m overall, east wing widened to 6.6 m, recessed-panel piers and higher parapet run. Fragmented flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

