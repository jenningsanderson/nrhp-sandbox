---
nrhp_ref: '82001656'
name: Russell-Williamson House
state: arizona
county: yuma
city: Yuma
address: 652 2nd Ave.
gers_id: fe2d0657-5e28-42df-95fd-907a1e759346
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62241505
lat: 32.71513247
eave_height_m: 3.2
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001656.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001656.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001656
sculpt: sculpt.py
anchor:
  lon: -114.62241505
  lat: 32.71513247
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007bf42b42d6a75cc0773c77cc8a5b4040cef28645d6a75cc06c66e377895b40401b8d32d1d6a75cc05424157c895b40406e8b8dd4d6a75cc0850a0e2f885b4040a565a4ded3a75cc067953e19885b4040340983d7d3a75cc04285d9ba8a5b40407bf42b42d6a75cc0773c77cc8a5b4040
  bbox:
  - -114.6224872
  - 32.7150909
  - -114.6223048
  - 32.7151733
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001656 — Russell-Williamson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

One-story frame house, basic rectangle about 20ft wide x 50ft deep, hip roof over main body, offset gable over bay window on front facade, recessed porch beside bay with main entry on two round columns, composition shingles, clapboard walls, decorative floral molding from circular ventilator in front gable. Photo: front gable with circular vent, porch left, bay right. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `fe2d0657-5e28-42df-95fd-907a1e759346` v4, score 26.9, dist 13.1 m,
area 136.3 m², height 4.491901397705078, sources ['Microsoft ML Buildings'], name None.
identity_held: reassigned from marginally nearer f35bd201 (13x14m, north neighbour) to fe2d0657 (17m deep E-W x 9m wide, directly west of point) by 20x50ft size/orientation convergence; assumptive.
Anchor = footprint ring vertex-mean (-114.62241505, 32.71513247), never the NRHP point [-114.62216501799998, 32.71514455300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.9×16.9 m frame (u at -91.0°, front E at +v);
   modelled main mass u -4.2..4.2, v -5.8..9.4 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Modelled width cut from 8.35 m to documented 20 ft front (6.10 m; depth kept ~50 ft), restoring offset bay/porch composition; ventilator centred in the bay gable.

Heights eave 3.2 m / total 5.1 m from nomination dimensions, story count and
photo proportion. Palette wall [0.86, 0.8, 0.68, 1], roof [0.45, 0.4, 0.35, 1], texture clapboard.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001656 Russell-Williamson House

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/4/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Modelled width (8.4 m) is well over documented 20 ft front width, diluting offset bay/porch composition; identity is assumptive reassignment
footprintProblem: none

## Critique
Offset front gable over bay projection, circular gable ventilator, recessed porch on two round columns, hip main roof and clapboard palette are present and match photo composition. Floral molding not modelled (acceptable at scale).

## Regression / detail check
Bay/porch asymmetry and disc vent check out; openings regular, no invented chimney/signage.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: identity is assumptive reassignment and floral molding is absent; openings generic
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Width cut to documented 20 ft front with ~50 ft depth, restoring offset bay/porch composition; circular ventilator centred in bay gable, recessed porch on round columns, hip main roof and clapboard palette present.

Regression/detail check: Vs stage-3: width/ventilator correction; bay/porch rhythm regular, no invented chimney/dormer.
