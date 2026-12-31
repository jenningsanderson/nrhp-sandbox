---
nrhp_ref: 86002256
name: Riverside Hotel
state: nevada
county: washoe
city: Reno
address: 17 S. Virginia St.
gers_id: 24051f53-5136-425a-b012-c73fe988d10a
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.81265423636364
lat: 39.52447499090909
eave_height_m: 19.5
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002256
anchor:
  lon: -119.81265423636364
  lat: 39.52447499090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000005f8fd32101f45dc08da08c4c1bc34340d13c8045fef35dc0e03c8b941cc34340c4fbbb8800f45dc0aafef79628c3434053b3075a01f45dc08c2d043928c34340524e0f6503f45dc05762f94e27c343404c91d7de02f45dc02946f18524c343401b77949405f45dc00c61904f23c34340219628d604f45dc0a3186a5e1fc34340ce80c4c004f45dc0915154ec1ec34340347d1b0703f45dc0c6ee4cb21fc34340c9fa720b02f45dc043f68b2320c343405f8fd32101f45dc08da08c4c1bc34340
  bbox:
  - -119.8128406
  - 39.5242706
  - -119.8123945
  - 39.5246762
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

# 86002256 — Riverside Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1926-27 six-story red brick Period/Gothic Revival hotel, terra-cotta decoration, originally T-shaped, 1950 casino wing west, east facade slightly projecting central pavilion flanked by five-story terra-cotta slanted bays, 2nd-5th paired/triple 1/1 windows zigzag spandrels, 6th Gothic arched terra-cotta surrounds, stepped brick parapet, central pediment Gothic tracery (Section 7; photo south/east elevations).

Cache: `cache-tranche2-5b/86002256-Text.pdf`, `86002256-Photos.pdf`, `86002256-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 37.2, 2.8 m, 892 m2. Anchor = footprint ring vertex-mean (-119.8126542, 39.5244750),
never the NRHP point. Footprint 892 m2, score 37.2, dist 2.8 m,
Overture name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 9 front bays, 5 side/rear bays, 6 floor(s),
   rect openings, features ['parapet_stepped', 'bands', 'bay_front', 'sign_band'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 19.5 m, total 21.5 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 14.867287635803223 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled to 25.7x18.2 m, projecting central pavilion, slanted bay boxes with window stacks, Gothic sixth-story front windows, stepped parapet.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 86002256 Riverside Hotel

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/86002256-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Six-story block 41.5x33.1 m (1374 m2 vs 887 m2 footprint); central pavilion and terra-cotta slanted bays missing, sixth-story Gothic surrounds modelled as plain rectangles, stepped parapet absent.
footprintProblem: too-big

## Assessment
Brick hotel massing and nine-bay rhythm are present, but the east facade composition in Section 7 is not modelled.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled to 25.7x18.2 m, projecting central pavilion, slanted bay boxes with window stacks, Gothic sixth-story front windows, stepped parapet.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled to 25.7x18.2 m, projecting central pavilion, slanted bay boxes with window stacks, Gothic sixth-story front windows, stepped parapet.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

