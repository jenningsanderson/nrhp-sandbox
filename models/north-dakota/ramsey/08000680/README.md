---
nrhp_ref: 08000680
name: Methodist Episcopal Church
state: north-dakota
county: Ramsey
city: Devils Lake
address: 601 5th St. NE.
gers_id: 24516ce5-d853-49e2-a831-ceaf6e991467
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Projecting bays/pilasters/pediments
  added but four-side pediment roof planes render messy/overlapping.
lon: -98.85697805
lat: 48.1154212625
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000680
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Projecting bays/pilasters/pediments
    added but four-side pediment roof planes render messy/overlapping.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.85697805
  lat: 48.1154212625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000015b655ffd6b658c0614fe042c30e4840e51ab0f5d6b658c0b73a4a6fc90e4840eaa001abd9b658c0f2f6d676c90e4840d25e33afd9b658c0948444dac60e4840d2eb0555d9b658c0ffc46dd9c60e48405b8af557d9b658c0b97a04edc40e4840fce07cead8b658c024bb2decc40e4840bb1f01edd8b658c0decce847c30e484015b655ffd6b658c0614fe042c30e4840
  bbox:
  - -98.8570364
  - 48.1153339
  - -98.8568701
  - 48.1155232
publishable: false
---

# 08000680 — Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Methodist Episcopal Church 1915 Classical Revival/Romanesque, 43ft wide x 68ft deep, projecting bays all four sides with terra-cotta pilasters simplified Roman Doric supporting gable pediments, hip roof flat center shallow pitch, front entry south, 1959 north and 2005 east additions excluded. Photos placeholder; figures in Text PDF. Section 7 read.

Chosen GERS `24516ce5-d853-49e2-a831-ceaf6e991467` v2, score 32.8, dist 7.2m,
area 227.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 7.2m score 32.8, 43x68ft church in outline; additions excluded; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-98.85697805, 48.1154212625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.8m, total 10.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Projecting bays with terra-cotta Doric pilasters and gable pediments on four sides barely legible. Photos placeholder, figures in Text PDF. Stage-5 fix: brick via baseColorFactor, projecting bays with terra-cotta Doric pilasters and gable pediments on all four sides plus entablature band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
