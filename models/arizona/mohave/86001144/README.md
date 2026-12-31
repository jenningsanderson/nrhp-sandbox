---
nrhp_ref: '86001144'
name: House at 809 Grand View
state: arizona
county: mohave
city: Kingman
address: 809 Grand View
gers_id: 33c7c3df-cf2e-47b8-b15c-aadfb24ff302
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.06159562
lat: 35.19602608
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001144
sculpt: sculpt.py
anchor:
  lon: -114.06159562
  lat: 35.19602608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003e3b8501f0835cc0dc35d71f1799414020ddbefdef835cc00a383a9d1a994140a2c90fa6f2835cc046f4c6a41a9941402b68ffa8f2835cc0c40776fc1799414096d9d605f2835cc09a88c8fa17994140e9d73109f2835cc0ef9293e4149941405b37ef49f1835cc031540fe21499414031b84148f1835cc0dd4f7c6b16994140a317ff88f0835cc01e11f868169941400e582888f0835cc006b58421179941403e3b8501f0835cc0dc35d71f17994140
  bbox:
  - -114.0616858
  - 35.1959498
  - -114.0615229
  - 35.1961256
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001144 — House at 809 Grand View

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

Post-1923 Spanish Colonial Revival, 1 story 37x25ft, frame/stucco, gable+hip+flat Spanish-tile roof, flat parapet/boxed eaves, multi-lite and 1/1 windows, recessed porch entry offset in facade, square corner tower and recessed central entry (inventory form pp.1-2, photo NW). Text PDF not digitized (placeholder).

## Match decision

Chosen GERS `33c7c3df-cf2e-47b8-b15c-aadfb24ff302` v4, score 37.0, dist 3.0 m,
area 205.4 m², sources ['Microsoft ML Buildings']. score37.0 d3.0m area205.4, margin 9.9; footprint larger than 37x25ft inventory dims (additions/merged), model uses inventory width, identity_held footprint-too-big.
Anchor = footprint ring vertex-mean (-114.06159562, 35.19602608), never the NRHP point
(-114.06148975199994, 35.19609295600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.3×11.0 m block on footprint axes (u at 179.6°,
   front at +v), hip roof, 1 floor(s), eave 3.4 m / total 5.2 m.
2. Openings/features: front bays [0.18, 0.82], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (recessed), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): flat/parapet main roof (tile only tower/gable), depth cut to 37x25ft plan, bolder corner tower and offset arched recessed entry. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001144 House at 809 Grand View

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001144-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/3/2/2 = 2.20
Verdict: HELD
Largest discrepancy: Square 11.3x11.0m hip-roof block vs 37x75ft 1-story Spanish Colonial Revival plan with mostly flat/parapet roof, tile only on tower/gable portions
footprintProblem: too-small

## Critique
Form: gable+hip+flat, Spanish tile+built-up, flat parapet/boxed eaves, recessed offset porch, stucco. Render shows a dominant all-tile hip roof over a near-square block, sparse openings, corner tower present but porch/entry rhythm not legible. Sculptor misread dims as 37x25ft; form reads 37x75, so footprint/model are too small in depth, not too big.

## Regression / detail check
Window regularity ok but too sparse; silhouette wrong: full tile hip replaces flat parapet + small tower cap; no signage expected.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001144-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint 205.4m2 vs 37x25ft inventory plan (README; prior 37x75 reading not sustained) — model inventory-sized on an oversize/merged footprint
footprintProblem: too-big

### Critique
Stage-5 flat/parapet main roof with tile only on tower/gable caps and offset arched recessed entry fixes the stage-3 all-tile hip; stucco/tile palette credible. Openings remain sparse with bowtie triangulation and side wall largely blank.

### Regression / detail check
No complexity regression; silhouette improved (parapet+tower cap, not full hip). Window regularity ok but sparse; porch columns regular.
