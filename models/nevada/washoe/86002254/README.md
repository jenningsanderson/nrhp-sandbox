---
nrhp_ref: 86002254
name: Washoe County Courthouse
state: nevada
county: washoe
city: Reno
address: 117 S. Virginia St.
gers_id: 2a35086a-aeb1-4c12-ab14-f36ea6e636f2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.8138814
lat: 39.52391170869565
eave_height_m: 9.0
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002254
anchor:
  lon: -119.8138814
  lat: 39.52391170869565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002f000000e01115aa1bf45dc051908e6104c3434016b8e11c1af45dc01435e213fcc24340705cc64d0df45dc01d6f97a201c3434040d2f1e20ef45dc001f50b1b0ac34340d9e9077511f45dc019c748f608c3434015bd9d8e11f45dc07282db7f09c3434039961c1c11f45dc0e92807b309c343403fc91d3611f45dc001231e3f0ac34340eb85a7fc10f45dc0729648580ac343407a9cb34f11f45dc000790a140cc34340cddf298911f45dc0fa4509fa0bc34340c7f143a511f45dc0a0fa07910cc343403e22a64412f45dc0355eba490cc343405cae7e6c12f45dc07633a31f0dc34340fbe18c0615f45dc03b0785f70bc34340e917db5a15f45dc02f2581bc0dc343406e02678412f45dc0044477ff0ec34340f0f78bd912f45dc08c214ac510c34340fe0a3e7210f45dc0a9d898d711c34340e563778112f45dc009185dde1cc343401a2f826b13f45dc0f14b58761cc343406d16d45c13f45dc0b633a7261cc34340ae44454115f45dc04bdf104f1bc3434084ae8e2d15f45dc00a945ee51ac343404dee1c6f17f45dc02294ade419c343406519e25817f45dc0ff8fb86c19c343407003e38519f45dc07ccb417518c34340d5100b6b19f45dc0a692a6e617c34340e6fffa8d1bf45dc00c8c61f316c343401c89867b1bf45dc0713d659016c34340c7f7205f1df45dc09ca8a5b915c34340a4946b651df45dc09cd6b7dd15c34340563c3fd61df45dc0b9ef62ab15c34340684b0cb81df45dc0efc0a50815c34340d9767f611ef45dc09c6626bd14c34340bbeaa6391ef45dc0f05014e813c34340c162c3891ef45dc0f02202c413c34340e5f9c21a1df45dc029f8b7150cc3434057b5a4a31cf45dc0ca1d914a0cc34340690c29f51bf45dc049efc0a508c34340f3e49a0219f45dc0d7474cf509c343407c2766bd18f45dc073405c8308c34340ad2aa0f515f45dc0a2629cbf09c34340245e9ece15f45dc0494be5ed08c34340a1be654e17f45dc043609b4308c3434089096af816f45dc0a945e97706c34340e01115aa1bf45dc051908e6104c34340
  bbox:
  - -119.8143639
  - 39.5233178
  - -119.813312
  - 39.5243185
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

# 86002254 — Washoe County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage-4 = judge gate on stage-3).

## Evidence

1909-11 two-story stone Classical Revival/Beaux Arts courthouse, five-bay east facade pilasters, granite foundation/full basement, central Corinthian portico paired end + two central columns, 11 granite steps, terra-cotta entablature, ribbed copper dome four pedimented windows; 1946/49 wings + 1963 modern addition (Section 7; photo south/east elevations). Model historic block within merged complex footprint.

Cache: `cache-tranche2-5b/86002254-Text.pdf`, `86002254-Photos.pdf`, `86002254-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

REASSIGNED: tranche point/candidate 554 m2 is ~500 m east of 117 S Virginia (wrong building); chosen Overture named 'Washoe County Courthouse' merged complex footprint at true site, model historic portion, footprintProblem merged-footprint, anchor unverified. Anchor = footprint ring vertex-mean (-119.8138814, 39.5239117),
never the NRHP point. Footprint 5498 m2, score None, dist None m,
Overture name 'Washoe County Courthouse', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 4 side/rear bays, 2 floor(s),
   rect openings, features ['portico6p', 'dome', 'steps', 'bands'].
3. Materials/refinement: palette/texture (ashlar), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 9.0 m, total 15.5 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 11.282668113708496 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Stage-5 fix

Rescaled historic block to 25.1x19.8 m, dome drum/cone enlarged to r3.2/3.55 m, facade pilasters and pedimented end-bay windows added. Merged-footprint flag retained.

Regression vs stage-3: render comparison, window/bay regularity preserved, silhouette details checked against Section 7/photo; see JUDGE.md. Awaiting independent re-judge (did not sculpt/judge/fix).

## Judge reviews

# Judge review — 86002254 Washoe County Courthouse

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
Judge: 300ef52e-ebce-47ec-b9c8-bbf29aa98484
Compared stage-3 render (pipeline/render_gltf_png.py; renderer texture/depth-sorting
artifacts not scored as model defects, materials scored from sculpt.py palette)
against README evidence, nomination Section 7/description in
cache-tranche2-5b/86002254-summary.txt and nomination photo sheet in cache-tranche2-5b
(substitute source where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/2.0 = 2.60
Verdict: HELD
Largest discrepancy: Historic block modelled 45.6x43.9 m inside merged complex footprint; dome is a small cone, portico columns/pilasters tiny against the slab, five-bay facade does not read.
footprintProblem: merged-footprint

## Assessment
Stone Classical Revival block, portico and dome are present in outline only; scale swamps every documented feature.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in render: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers, towers, signage, porch/portico, cross/dome) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Rescaled historic block to 25.1x19.8 m, dome drum/cone enlarged to r3.2/3.55 m, facade pilasters and pedimented end-bay windows added. Merged-footprint flag retained.

## Stage-5 fix + regression self-check (fix agent = judge agent above; NOT an independent re-judge)
Fix applied: Rescaled historic block to 25.1x19.8 m, dome drum/cone enlarged to r3.2/3.55 m, facade pilasters and pedimented end-bay windows added. Merged-footprint flag retained.
Regression vs stage-3 (render comparison): plan proportions now follow documented
dimensions/footprint area, window/bay regularity preserved (regular rectangles/arches,
no irregular overlapping openings added), silhouette details checked against
Section 7/photo (see fix list); no documented feature removed except where noted
in the fix. Stage-5 geometry saved as rounds/stage-5.gltf = candidate.gltf.
Verdict remains HELD at stage-4 scores above until an independent re-judge
(did not sculpt/judge/fix) scores stage-5. Ship everything, quality noted.

