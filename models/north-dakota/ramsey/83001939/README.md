---
nrhp_ref: '83001939'
name: St. Mary's Academy
state: north-dakota
county: Ramsey
city: Devils Lake
address: E. 7th St.
gers_id: c73adde1-571a-4fb3-b7c4-24f6ea0b2efb
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Buff brick/quoins/stringcourses
  improved; two-story Ionic portico/cross small and I-plan wing roofs still merge.
lon: -98.8479019375
lat: 48.115244125000004
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001939
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Buff brick/quoins/stringcourses
    improved; two-story Ionic portico/cross small and I-plan wing roofs still merge.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.8479019375
  lat: 48.115244125000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ea3587b542b658c0eaf06b7fc20e48406d59be2e43b658c0a9bf5e61c10e4840a1f07e8145b658c0de9ed623c30e4840304f424445b658c0499748b3c30e48405924dc1a47b658c060a5cc17c50e484004d8913449b658c07a9d1e25c00e4840db02f85d47b658c0f84e71c1be0e4840c464051a47b658c0033faa61bf0e4840558a1d8d43b658c04696ccb1bc0e484037887bd143b658c03ba69311bc0e4840d829560d42b658c0065152bbba0e48402d76a0f33fb658c0569929adbf0e48408bd4c5b741b658c08bee6a03c10e4840321697f441b658c021f6f873c00e4840a3b7d33142b658c01a1f1ca2c00e484020949cb841b658c0c79052bfc10e4840ea3587b542b658c0eaf06b7fc20e4840
  bbox:
  - -98.8482181
  - 48.1150736
  - -98.8476533
  - 48.1153898
publishable: false
---

# 83001939 — St. Mary's Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

St Marys Academy massive 3-story I-shaped Neo-Classical, raised granite boulder/cut granite foundation, buff brick light mottled Hebron trim quoins relieving arches stringcourse, pink Kettle River sandstone keystones/sills, regular 1/1 windows flat jack arches, hipped central roof merging gabled south/hipped north wing roofs, end bays hipped, round gable windows zinc wreaths, surviving dormers/chimney, 2-story front portico clusters of three Ionic colossal columns, cross on cornice. Section 7 read; Photos PDF fetched.

Chosen GERS `c73adde1-571a-4fb3-b7c4-24f6ea0b2efb` v2, score 60.4, dist 1.9m,
area 657.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: named Saint Marys Academy footprint dist 1.9m score 60.4.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-98.8479019375, 48.115244125000004), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.5m, total 15.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Two-story Ionic portico and cross absent/weak; I-plan wing roofs merge chaotically, quoins/stringcourse missing. Stage-5 fix: buff brick via baseColorFactor, two-story Ionic portico entablature and pediment, alternating quoins, stringcourses, round gable windows and cross on portico cornice. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
