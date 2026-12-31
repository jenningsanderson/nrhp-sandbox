---
nrhp_ref: 100006742
name: Holdsworth House-Aspenholme-Pines Lodge
state: colorado
county: custer
city: Westcliffe
address: 379 Chalice Dr.
gers_id: 7b562361-1428-461e-bc9e-378b8235ec66
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.59479425
lat: 38.1679975
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006742
sculpt: sculpt.py
anchor:
  lon: -105.59479425
  lat: 38.1679975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000062122ee411665ac00d6fd6e07d15434010ecf82f10665ac07ee200fa7d15434051db865110665ac03fe08101841543408cbfed0912665ac0ce6c57e88315434062122ee411665ac00d6fd6e07d154340
  bbox:
  - -105.594851
  - 38.167904
  - -105.594738
  - 38.168091
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006742 — Holdsworth House-Aspenholme-Pines Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): no digitized nomination; form inferred from name/footprint only; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (none (not digitized))

Nomination Text/Photos PDFs not digitized (cached placeholders). Name/form only: Holdsworth House-Aspenholme-Pines Lodge, point-in-footprint 187m2 9.2x20.4m. Two-story wood lodge form, gable roof, porch and chimney are INFERENCE, not evidence.

## Match decision

Chosen GERS `7b562361-1428-461e-bc9e-378b8235ec66` v1, score 90.0, dist 0.0 m,
area 187.1 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-105.59479425, 38.1679975), never the NRHP point [-105.59477899999996, 38.167962000000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.4×9.2 m block on footprint axes (u at 92.1°,
   front at +v), gable_u roof, eave 6.0 m / total 8.2 m.
2. Openings/features: 4 front bays, 2 floor(s), features: porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.62, 0.48, 0.36, 1] roof [0.25, 0.24, 0.26, 1],
   texture wood. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100006742 Holdsworth House-Aspenholme-Pines Lodge

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. No NPS photos (not digitized); judged on README evidence statement only.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/2.5/3.5 = 2.70
Verdict: HELD
Largest discrepancy: No digitized nomination text/photos exist to verify against; two-story gable lodge, porch, chimney and wood palette are pure inference from name/footprint, so identity features cannot be confirmed.
footprintProblem: none known; point-in-footprint 187m2 identity, form unverified
