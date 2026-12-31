---
nrhp_ref: '00001266'
name: Angulo--Hostetter House
state: arizona
county: maricopa
city: Mesa
address: 150 North Wilbur
gers_id: fcf606a5-91f6-45de-a81a-3d8334fce15e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8253478
lat: 33.4191714
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001266
sculpt: sculpt.py
anchor:
  lon: -111.8253478
  lat: 33.4191714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008d7c5ef1d4f45bc00f7f4dd6a8b540405df8c1f9d4f45bc03aae4676a5b5404043c9e4d4cef45bc058c7f143a5b54040724d81cccef45bc02d98f8a3a8b540408d7c5ef1d4f45bc00f7f4dd6a8b54040
  bbox:
  - -111.825499
  - 33.419106
  - -111.825122
  - 33.419215
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001266 — Angulo--Hostetter House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1902 one-storey stucco Colonial Revival/Queen Anne, 35x30ft, gable-on-hip asphalt roof, shed dormer front, scalloped shingle gables/dormer, 10x30ft full-front porch on four turned posts, central door, leaded front windows. Photo 1 viewed.

## Match decision

Chosen GERS `fcf606a5-91f6-45de-a81a-3d8334fce15e` v2, score 28.9, dist 11.1 m,
area 396.8 m², margin vs next listed candidate 6.2.
nearest 11.1m score28.9 west of Wilbur but 35m-long merged footprint; modelled block shrunk to documented size at east/street end; identity_held merged.
Anchor = footprint ring vertex-mean (-111.8253478, 33.4191714), never the NRHP point
(-111.82500408499999, 33.41922689100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): flat panel openings/dormer window; scalloped-shingle gable in roof palette with shingle courses. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 3.2 m / total 5.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.9, 0.86, 0.78, 1], roof [0.32, 0.3, 0.3, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 00001266 Angulo--Hostetter House

Scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: merged 35 m footprint: modelled house shrunk/offset to street end, identity not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

One-storey block, hip roof, front shed dormer and full-front porch on four posts with central door are legible and match photo massing; stacked upper gable block only approximates gable-on-hip/scalloped shingle gables. Openings regular but bowtie. Palette from sculpt.py/README: pale stucco, dark asphalt roof, dark glass.

Regression/detail: porch attached/legible with posts and steps, dormer documented, no unevidenced chimney/signage, no accent-black bands, no floating openings. Footprint 2 (<3) because chosen footprint is merged/oversize (396.8 m2, score 28.9, 11.1 m) and block was shrunk/offset; identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 35 m footprint: modelled house shrunk/offset to street end, identity not proven
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat panel openings/dormer window and scalloped-shingle gable courses improve identity; hip roof, shed dormer, full-front porch on four posts with central door match photo. Palette: pale stucco, dark asphalt roof, dark glass (renderer ignores texture). Regression/detail: porch attached/legible, no floating openings, no unevidenced chimney/signage; merged-footprint identity cap unchanged at footprint 2 (<3), so held despite geometry gains.
