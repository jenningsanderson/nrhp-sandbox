---
nrhp_ref: 80003966
name: Salina Hospital
state: utah
county: sevier
city: Salina
address: 330 West Main St.
gers_id: 5d1bfebd-ea70-4607-bc17-8c4ffedb5268
overture_version: 1
status: held
lon: -111.86585533333334
lat: 38.95797951666666
eave_height_m: 7.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003966
anchor:
  lon: -111.86585533333334
  lat: 38.95797951666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e71bd13d6bf75bc07742f9cca37a4340e71bd13d6bf75bc0dea34808a07a4340ff7744856af75bc0dea34808a07a4340ff7744856af75bc03a353c62997a4340f4177ac468f75bc03a353c62997a43400c5a48c068f75bc00b02d0cda37a4340e71bd13d6bf75bc07742f9cca37a4340
  bbox:
  - -111.8659205
  - 38.9578059
  - -111.8657685
  - 38.9581239
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
---

# 80003966 — Salina Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Prairie School two-story brick hospital, stucco trim: two-story front (south) portion with low hipped roof projecting from flat-roofed central mass, continuous wide cornice, horizontal windows/spandrels, four full-height brick piers with corbelled stucco capitals, segmental-arch side windows, east annex joined by breezeway (annex not modelled). NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint, score 90, 375.5m2 13.2x35.2m N-S trace at 330W Main; front width/depth converge. Strong match.
Anchor = footprint ring vertex-mean (-111.86585533333334, 38.95797951666666), never the NRHP point [-111.86577261299999, 38.957839517000025].
Footprint 375.5 m2, dist 0.0 m, score 90.0, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 7.0 m, total 8.2 m. Eave 7.0m two stories, front hip to 8.2 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): massing split into projecting front block (low hip, wide continuous cornice) and flat-roofed central mass with parapet/coping, depth trimmed where trace merges annex; four full-height brick piers with stucco capitals, grouped horizontal windows/spandrels, centred arch entrance, brick colour. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 2/2/2/2/3 = 2.20 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003966 Salina Hospital

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 2/2/2/2/3 = 2.20
Verdict: HELD
Largest discrepancy: Massing reads as a long warehouse bar under one hip roof: the documented two-story front (south) portion with low hipped roof projecting from a flat-roofed central mass, wide continuous cornice, four full-height brick piers with corbelled stucco capitals and horizontal window/spandrel bands are all missing; side elevation is nearly blank with four small arched windows.
footprintProblem: merged

## Fix instructions
1. Split massing: projecting two-story front block with low hip roof + flat-roofed central mass behind, parapet/cornice line continuous and wide.
2. Add four full-height front piers with stucco capitals, horizontal grouped windows with stucco spandrels, centered entrance.
3. Segmental-arch side windows at regular bays on both floors; brick with stucco trim, not tan.
4. Check the 35.2 m N-S footprint against the east annex/breezeway (annex not to be modelled) — footprint may be merged.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Front hip/flat-roof split and brick colour now read, but grouped horizontal windows/spandrels and four full-height piers with stucco capitals remain weak, side windows are tall slits, and the model is trimmed from the merged annex footprint.
footprintProblem: merged
Regression check: Massing split, parapet and brick improve on stage 3's warehouse bar; regression: a thin canopy slab floats on the side and openings are slit-like. Detail: cornice/capitals suggested only.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
