---
nrhp_ref: 02000669
name: Episcopal Church of the Advent--Guild Hall
state: north-dakota
county: Ramsey
city: Devil's Lake
address: 501 6th St. E.
gers_id: f6c4e5f9-e20c-40b3-b367-0c4796da730c
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stone colour/buttresses/rose
  present; double-pitched spire renders slab-like and nave windows sparse, Guild Hall excluded.
lon: -98.85855521666667
lat: 48.1140901
eave_height_m: 5.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000669.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000669.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000669
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stone colour/buttresses/rose
    present; double-pitched spire renders slab-like and nave windows sparse, Guild Hall excluded.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.85855521666667
  lat: 48.1140901
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000024a58faff3b658c09831056b9c0e4840b96466b0f3b658c063f030ed9b0e48403039a407f4b658c0f8af07ee9b0e4840b9d7930af4b658c0649a44189a0e4840420356b3f3b658c0cfda6d179a0e484089e0c9b8f3b658c0c552c9a5960e4840d26751e9f1b658c048d5c0a0960e48408a8adde3f1b658c0525d65129a0e4840b5e1b034f0b658c0d5df5c0d9a0e48402c43c131f0b658c069f51fe39b0e484001ecede0f1b658c0e67228e89b0e48406c2c17e0f1b658c01bb4fc659c0e484024a58faff3b658c09831056b9c0e4840
  bbox:
  - -98.8586451
  - 48.1139718
  - -98.8584103
  - 48.1141485
publishable: false
---

# 02000669 — Episcopal Church of the Advent--Guild Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Episcopal Church of the Advent 1886 stone church, nave/chancel 24.5x61ft N-S, bell tower 10x9ft offset SW corner serving as entrance, chapel/sacristy 26.5x17ft east of chancel, Gothic pointed-arch stained-glass windows, rose window, asphalt-shingle roof, bell tower double-pitched spire. Guild Hall 1912 north excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `f6c4e5f9-e20c-40b3-b367-0c4796da730c` v1, score 90.0, dist 0.0m,
area 218.3m2, sources ['OpenStreetMap']. Identity: point-in score 90; complex with Guild Hall north, principal stone church modeled, held.
Status: held pending judge. Held: point-in but complex (church+Guild Hall); church only modeled, held.
Anchor = footprint ring vertex-mean (-98.85855521666667, 48.1140901), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 9.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Stone walls beige; rose window, buttresses and tall double-pitched spire weak/short; Guild Hall excluded. Stage-5 fix: stone via baseColorFactor, tall double-pitched spire replacing cone, rose window disc in front gable, capped buttresses on both nave sides and stone base band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
