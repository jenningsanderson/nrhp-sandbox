---
nrhp_ref: 99000267
name: Frey Ranch
state: nevada
county: washoe
city: Reno
address: 1140 W. Peckham Ln.
gers_id: 8d24b9c3-dd03-40fb-9cc2-e00e28308fe5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.80833231428572
lat: 39.48723928571428
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000267
anchor:
  lon: -119.80833231428572
  lat: 39.48723928571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000028f04e3ebdf35dc07eb960ba5abe434065faca28bbf35dc072af82ce5abe4340acd73e2ebbf35dc0efca2e185cbe43406bd1a7fabaf35dc0184adc195cbe4340230b3d07bbf35dc0edecd0555fbe4340b2c52412bbf35dc05797530262be4340ed61d45abdf35dc0392284ec61be434028f04e3ebdf35dc07eb960ba5abe4340
  bbox:
  - -119.8084323
  - 39.4871438
  - -119.8082873
  - 39.487366
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000267 — Frey Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

c.1870-75 large Folk Victorian main ranch house 3,400 sq ft, wood-frame red brick veneer American bond, irregular L plan four phases, L-shaped porch north+east slender square posts scroll brackets pendants turned balusters, east balcony gabled dormer door, 2/2 windows segmental arches later sections, steep cedar-shake roof boxed eaves, two interior brick chimneys; cookhouse/creamery/garage separate not modelled (Section 7; photo front through trees).

Cache: `cache-tranche2-5b/99000267-Text.pdf`, `99000267-Photos.pdf`, `99000267-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 37, 3.4 m, 288 m2 vs main floor ~158 m2 + porch/additions. Anchor = footprint ring vertex-mean (-119.8083323, 39.4872393),
never the NRHP point. Footprint 288 m2, score 36.6, dist 3.4 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['porch_wrap', 'dormers2', 'chimney2'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 5.406939506530762 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 10.4x13.5 m, east balcony with rail, segmental-arch side windows, porch scroll brackets.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 99000267 Frey Ranch

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/99000267-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/3.0/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Main block 12.3x23.3 m (286 m2 vs ~158 m2 main floor); L porch, east balcony and segmental-arch windows swamped by slab and dominant roof.
footprintProblem: too-big

## Assessment
Brick Folk Victorian massing, wrap porch, dormers and chimneys are present at inflated depth.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 10.4x13.5 m, east balcony with rail, segmental-arch side windows, porch scroll brackets.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 10.4x13.5 m, east balcony with rail, segmental-arch side windows, porch scroll brackets.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

