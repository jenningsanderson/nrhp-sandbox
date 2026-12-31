---
nrhp_ref: 92001257
name: California Building
state: nevada
county: washoe
city: Reno
address: 1000 Cowan Dr., Idlewild Park
gers_id: 755db039-5378-45e3-b197-84518b83494e
overture_version: 3
status: finished
held_reason: null
lon: -119.83448388571428
lat: 39.52197318571428
eave_height_m: 5.5
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001257.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001257.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001257
anchor:
  lon: -119.83448388571428
  lat: 39.52197318571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000995077546bf55dc0400d2950d5c243405128b0a56cf55dc08fbc186fd0c24340876c205d6cf55dc09593f540d0c24340b40012f266f55dc0fc5069c4ccc2434073a72a2364f55dc0a4f732f6cac24340bccff1d162f55dc0bf886cd6cfc2434025743c0b67f55dc0b8edd68dd2c24340995077546bf55dc0400d2950d5c24340
  bbox:
  - -119.8347563
  - 39.5218189
  - -119.8341565
  - 39.5221348
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001257 — California Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1927 Mission Revival California Building, rectangular 150 ft E-W x 50 ft N-S, beige stucco, gable roof eaves 18 ft ridge 22 ft red Spanish clay tile exposed rafters, arched openings/bell-arch entry accentuated north facade with piers (Section 7; photo north arcade).

Cache: `cache-tranche2-5b/92001257-Text.pdf`, `92001257-Photos.pdf`, `92001257-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 115, point-in, name match, 867 m2 vs documented 697 m2 (porch/arcade). Anchor = footprint ring vertex-mean (-119.8344839, 39.5219732),
never the NRHP point. Footprint 867 m2, score 115.0, dist 0.0 m,
Overture name 'California Building', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 7 front bays, 2 side/rear bays, 1 floor(s),
   arch openings, features ['arcade', 'parapet', 'steps'].
3. Materials/refinement: palette/texture (stucco), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 5.5 m, total 6.7 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 7.019012928009033 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 43.8x14.6 m (documented 150x50 ft), arcade piers along north front, taller bell-arch entry.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 92001257 California Building

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/92001257-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.0/3.0/2.5/4.0/3.0 = 3.10
Verdict: HELD
Largest discrepancy: Depth 18.7 m vs documented 50 ft (15.2 m); north arcade piers and bell-arch entry weak, arches small against the long stucco slab.
footprintProblem: none

## Assessment
150 ft Mission Revival length, beige stucco and red tile gable are close; arcade identity needs strengthening, not remassing.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 43.8x14.6 m (documented 150x50 ft), arcade piers along north front, taller bell-arch entry.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 43.8x14.6 m (documented 150x50 ft), arcade piers along north front, taller bell-arch entry.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

