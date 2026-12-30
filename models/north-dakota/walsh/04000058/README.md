---
nrhp_ref: 04000058
name: Nordre Trefoldegheds Menigheds
state: north-dakota
county: Walsh
city: Nash
address: 6 mi. W and 3/8 mi. S of jct. of US 81 and Cty Rte. 9
gers_id: 4ae9d944-fbb9-424b-8f3f-d3fb2e628405
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall square tower/lantern/six-sided
  spire now read, but nave Gothic windows cluster rather than even symmetrical rhythm.
lon: -97.55844433333334
lat: 48.46568141666666
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000058
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall square tower/lantern/six-sided
    spire now read, but nave Gothic windows cluster rather than even symmetrical rhythm.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.55844433333334
  lat: 48.46568141666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000355f251fbb6358c063f030ed9b3b4840889fff1ebc6358c063f030ed9b3b4840889fff1ebc6358c08c834bc79c3b48400fed6305bf6358c02d7b12d89c3b48400fed6305bf6358c0c8b5a1629c3b484092b1dafcbf6358c0c8b5a1629c3b48407a6f0c01c06358c0460bd0b69a3b48406ff59cf4be6358c0758f6cae9a3b48406ff59cf4be6358c0ff5e0a0f9a3b4840a0e1cd1abc6358c02ee3a6069a3b4840b8239c16bc6358c087fa5dd89a3b4840355f251fbb6358c0b77efacf9a3b4840355f251fbb6358c063f030ed9b3b4840
  bbox:
  - -97.558594
  - 48.465638
  - -97.558296
  - 48.465724
publishable: false
---

# 04000058 — Nordre Trefoldegheds Menigheds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

North Trinity Lutheran 1893 Gothic Revival white clapboard church, E-W linear plan: 12ft-square 2-story steeple entry tower at east with fish-scale-shingled lantern, Gothic louvered openings, six-sided spire with cross; front-gabled nave; dropped front-gabled west wing; concrete foundation; symmetrical Gothic-arch double-hung windows. Section 7 read; Photos PDF fetched.

Chosen GERS `4ae9d944-fbb9-424b-8f3f-d3fb2e628405` v4, score 30.5, dist 9.5m,
area 164.5m2, sources ['Microsoft ML Buildings']. Identity: assumptive: nearest footprint 9.5m score 30.5, linear church plan in outline; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-97.55844433333334, 48.46568141666666), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 7.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Steeple tower is too fat/short with conical cap vs tall square tower, lantern and six-sided spire; nave windows sparse. Stage-5 fix: taller square tower stage, fish-scale lantern with Gothic louvers on four faces and six-sided spire replacing squat cone; nave Gothic rhythm reinforced. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
