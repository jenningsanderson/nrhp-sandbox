---
nrhp_ref: 92001700
name: Immaculate Conception Church
state: nevada
county: washoe
city: Sparks
address: 590 Pyramid Way
gers_id: 6b396728-ccbe-4884-972a-b26d39ee28d3
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.75259559999999
lat: 39.53825761
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001700
anchor:
  lon: -119.75259559999999
  lat: 39.53825761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006101a7d22af05dc001fa7dffe6c4434055e0bfd42af05dc042fd78f9e7c4434037efeeb72cf05dc0b34291eee7c4434031d3f6af2cf05dc0f6b3588ae4c44340733bea9e2bf05dc008f13790e4c44340131ca89d2bf05dc0c172840ce4c44340f1c1c65029f05dc079ac1919e4c4434050e1085229f05dc0bbf7cb82e4c443405776662728f05dc0cd34ab88e4c4434068b3452d28f05dc0e3b2c00de7c443406101a7d22af05dc001fa7dffe6c44340
  bbox:
  - -119.7527294
  - 39.5382095
  - -119.7524508
  - 39.5383293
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

# 92001700 — Immaculate Conception Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1932 one-and-half-story Mediterranean Revival brick church, cruciform plan, common-bond red brick, medium-pitch red-tile gabled roof, five stepped semicircular arched facade windows columns cubiform capitals, cross at gable peak, 1970 one-story vestibule/porch + north shed wing arched openings, side pilasters five paired arched stained-glass sets (Section 7; photo front/side).

Cache: `cache-tranche2-5b/92001700-Text.pdf`, `92001700-Photos.pdf`, `92001700-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top by distance: 18.2 m, 251 m2 cruciform-scale footprint. Anchor = footprint ring vertex-mean (-119.7525956, 39.5382576),
never the NRHP point. Footprint 251 m2, score 21.8, dist 18.2 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 1 front bays, 5 side/rear bays, 1 floor(s),
   arch openings, features ['cross', 'porch', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 3.9044225215911865 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 10.6x18.5 m, five stepped arched facade windows, vestibule porch with shed roof.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 92001700 Immaculate Conception Church

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/92001700-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: Church modelled 12.9x23.8 m rectangular slab; cruciform plan, five stepped arched facade windows and vestibule porch do not read, cross tiny on dominant roof.
footprintProblem: too-big

## Assessment
Brick Mediterranean Revival gabled nave and cross are present, but facade composition from the photo is missing.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 10.6x18.5 m, five stepped arched facade windows, vestibule porch with shed roof.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 10.6x18.5 m, five stepped arched facade windows, vestibule porch with shed roof.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

