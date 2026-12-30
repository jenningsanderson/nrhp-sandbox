---
nrhp_ref: 85002406
name: McKinley Park School
state: nevada
county: washoe
city: Reno
address: Riverside Dr. and Keystone Ave.
gers_id: 6a1c8d2b-70c0-4d77-a67d-899e94507d1e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.82403978214286
lat: 39.52138322857143
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002406
anchor:
  lon: -119.82403978214286
  lat: 39.52138322857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d00000010351b75bef45dc02a920abec4c24340517d31a5bff45dc0ad8acb4cc4c2434039245a97bff45dc0e3b732f2c3c243409d8a0a8bc0f45dc019e59997c3c2434092c8e30ec0f45dc08631337dc0c243406302c81abff45dc05004ccd7c0c24340daab8f87bef45dc06a9ac129bdc243403f12407bbff45dc09fc728cfbcc24340bb41599dc1f45dc058ed5003bcc24340c177f6f0c0f45dc0fb52e4b5b7c243403e3db665c0f45dc08c8f053bb4c24340c39d0b23bdf45dc0a9746671b5c243409fc48c95bdf45dc00d480c4cb8c2434028ab3308bdf45dc0ae6de580b8c24340ab724639bdf45dc0b31078bbb9c243400bc33698bcf45dc0fa3207f7b9c2434076340ef5bbf45dc06bd44334bac24340f36cfbc3bbf45dc0d171daf8b8c24340ca350532bbf45dc09b16612fb9c24340b86eefbfbaf45dc03843bb54b6c243400d4ba885b7f45dc096e99788b7c24340c0208e1ab8f45dc0e28edc3fbbc2434001f9122ab8f45dc07cddd8a2bbc243408a4f4bbdb8f45dc06347e350bfc2434041c8c38cbaf45dc033ddeba4bec24340d00946cabbf45dc03958a42ebec24340ab8ceb84bcf45dc08a4457d8c2c2434046dbe7e7bcf45dc07d48ae51c5c2434010351b75bef45dc02a920abec4c24340
  bbox:
  - -119.8243173
  - 39.5211252
  - -119.8237013
  - 39.5216467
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

# 85002406 — McKinley Park School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1909 one-story stucco Mission Revival school 150x160 ft, U-shaped central court facing south, two-story central tower at base of U + one-story north wing, intersecting gables, scroll parapets on court wings, battered pilasters paired windows, arcade arched openings under tower, belt course (Section 7; photo south elevation).

Cache: `cache-tranche2-5b/85002406-Text.pdf`, `85002406-Photos.pdf`, `85002406-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

REASSIGNED: top candidates 147-202 m2 houses rejected; chosen named 'Mckinley Arts & Culture Center' 1567 m2 bbox53x58 at 69.8 m converging with 150x160 ft U-plan. Anchor unverified. Anchor = footprint ring vertex-mean (-119.8240398, 39.5213832),
never the NRHP point. Footprint 1567 m2, score 14.6, dist 69.8 m,
Overture name 'Mckinley Arts & Culture Center', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 7 front bays, 4 side/rear bays, 1 floor(s),
   arch openings, features ['tower_central', 'scrolled_parapet', 'arcade'].
3. Materials/refinement: palette/texture (stucco), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.4 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 5.911372184753418 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled overall to ~41x43 m, tower shortened with one-story north wing behind, arcade moved to court side under tower, scroll parapets on court wings, belt course.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 85002406 McKinley Park School

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/85002406-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: U wings 15 m wide and 55 m deep vs documented 150x160 ft overall; tower runs full depth at two stories, arcade arches sit on the street front instead of under the tower at the base of the U, scroll parapets missing.
footprintProblem: too-big

## Assessment
U-plan, central tower and Mission Revival palette read, but proportions are inflated and the court/arcade relationship is wrong.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled overall to ~41x43 m, tower shortened with one-story north wing behind, arcade moved to court side under tower, scroll parapets on court wings, belt course.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled overall to ~41x43 m, tower shortened with one-story north wing behind, arcade moved to court side under tower, scroll parapets on court wings, belt course.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

