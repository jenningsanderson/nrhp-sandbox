---
nrhp_ref: '88001045'
name: School House and Town Hall
state: vermont
county: Addison
city: Leicester
address: US 7 and Town Hwy. 1
gers_id: 85aadc12-54d6-4e1e-898c-363aea831892
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Massive paneled
  frontispiece pilasters, raking cornice/gable-return triangle, 6/6 muntins and strengthened eave cornice
  fix the stage-3 plain-trim discrepancy while retaining documented main/ell dimensions; still held because
  the frontispiece renders garbled, side/ell elevations are sparse, and main+ell footprint partition is
  inferred.
lon: -73.10856703333333
lat: 43.86623111666666
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001045
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Massive paneled
    frontispiece pilasters, raking cornice/gable-return triangle, 6/6 muntins and strengthened eave cornice
    fix the stage-3 plain-trim discrepancy while retaining documented main/ell dimensions; still held
    because the frontispiece renders garbled, side/ell elevations are sparse, and main+ell footprint partition
    is inferred.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: merged main+ell footprint partition inferred
sculpt: sculpt.py
anchor:
  lon: -73.10856703333333
  lat: 43.86623111666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ae049ceff14652c0182d9b94ddee454001ecede0f14652c081eb8a19e1ee4540725c7cc0f24652c0bca71721e1ee4540d780adb7f24652c0bb59283ee3ee45403cd05499f34652c08cd58b46e3ee454083c4d1b0f34652c08fa5b4a3ddee4540ae049ceff14652c0182d9b94ddee4540
  bbox:
  - -73.1086237
  - 43.8661371
  - -73.1085131
  - 43.8663109
publishable: false
---

# 88001045 — School House and Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Leicester School House and Town Hall c.1858: two-story wood clapboard late Greek Revival, main block 26x36ft gable facing green, 1-story ell 14x25ft offset 2ft west (Sec.7).
- Massive frontispiece wide paneled pilasters, raking box cornice gable returns, original slate main roof, 6/6 sash, fieldstone foundations.

## Match decision

confident (named Leicester Town Hall, score 43.0, 1.3m). Chosen 85aadc12-54d6-4e1e-898c-363aea831892 score 39.4, dist 0.6m,
area 133.8m2, Overture height 9.2, name None,
evidence ['dist 0.6m']. Anchor = footprint ring vertex-mean
(-73.10856703333333, 43.86623111666666), never the NRHP point [-73.10861916199997, 43.86631655600007].
Footprint problem: merged main+ell footprint partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m; Overture height 8.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 3.5). Identity: confident (score 39.4, dist 0.6m).
Largest discrepancy: Main block and ell dimensions track the documented 26x36ft and 14x25ft volumes, but massive paneled frontispiece pilasters, raking cornice/gable returns and 6/6 sash are plain trim and generic windows.

Stage-5 changes, addressing that discrepancy first: Frontispiece pilasters widened to massive paneled pilasters with recessed accent panels; raking cornice/gable-return triangle added on the front gable; 6/6 sash given muntin bars; eave cornice band strengthened. Main/ell documented dimensions retained.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
