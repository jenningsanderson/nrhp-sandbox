---
nrhp_ref: 94001471
name: Brown, Peleg, Ranch
state: nevada
county: washoe
city: Reno
address: 12945 Old Virginia Rd.
gers_id: a21810ec-fd44-45cf-bd54-d368c3d1d80e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.75020697272727
lat: 39.41196107272727
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001471.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001471.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001471
anchor:
  lon: -119.75020697272727
  lat: 39.41196107272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000004c91d7de02f05dc0708b4347bcb44340409e020503f05dc01c7343f8bcb4434075dc3a4904f05dc0d5c67d50bcb443406371491f04f05dc01da78d8fbbb4434075c5313704f05dc0656df882bbb44340bd2f78e203f05dc08ff2ddf7b9b443409fbaa8cc03f05dc01eadc502bab44340a591859e03f05dc04818062cb9b443401d3ee94402f05dc01e7fb3deb9b44340dbaa7f6b02f05dc089a53792bab44340ed5a8ccb02f05dc06a865451bcb443404c91d7de02f05dc0708b4347bcb44340
  bbox:
  - -119.7502616
  - 39.411901
  - -119.7501385
  - 39.4120169
publishable: false
footprint_problem: fragmented-footprint
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001471 — Brown, Peleg, Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1864 two-and-half-story Greek Revival main ranch house, T-shaped originally 44 ft front x 30 ft deep + 20x20 ft rear ell, clapboard cornerboards wide sill, symmetrical facades 6/6 sash pedimented surrounds, central door sidelights/transom, second-story central door to one-story porch deck, side gable wood shingle boxed cornice pedimented gable ends, interior brick chimneys near gable ends; foreman house/granary/cold storage/play house separate, not modelled (Section 7; photo front).

Cache: `cache-tranche2-5b/94001471-Text.pdf`, `94001471-Photos.pdf`, `94001471-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 37.4, 2.6 m, 85 m2 fragmented footprint (adjacent 48/86 m2 pieces are ell/outbuildings); model main house extended to documented 44x30 ft, footprintProblem fragmented-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.7502070, 39.4119611),
never the NRHP point. Footprint 85 m2, score 37.4, dist 2.6 m,
Overture name None, sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 4 front bays, 3 side/rear bays, 2 floor(s),
   rect openings, features ['porch', 'balcony', 'chimney2', 'steps'].
3. Materials/refinement: palette/texture (clapboard), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height None checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to documented 13.4x9.0 m, rear ell with gable roof, second-story central door. Fragmented flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 94001471 Brown, Peleg, Ranch

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/94001471-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.0/3.0/3.0/4.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Main house 15.6x11.3 m vs documented 44x30 ft; 20x20 ft rear ell missing, upper central door to porch deck absent, footprint is a fragment.
footprintProblem: fragmented-footprint

## Assessment
Greek Revival clapboard house, side gable, porch/balcony and twin chimneys read well; documented dimensions and ell are the gap.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to documented 13.4x9.0 m, rear ell with gable roof, second-story central door. Fragmented flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to documented 13.4x9.0 m, rear ell with gable roof, second-story central door. Fragmented flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

