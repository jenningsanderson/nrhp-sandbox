---
nrhp_ref: '96000311'
name: Old Stone Church
state: north-dakota
county: Cass
city: Buffalo
address: 206 N Wilcox Ave.
gers_id: 5b9f6b88-1ca1-48c2-afbd-94ffdcabb6cf
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Steep gable/porch
  read, but paired tall gable lancets and protruding quoins regress vs photo round gable window and uncut
  fieldstone; side lancets X forms.
lon: -97.55143761
lat: 46.92155955
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000311
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Steep gable/porch
    read, but paired tall gable lancets and protruding quoins regress vs photo round gable window and
    uncut fieldstone; side lancets X forms.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.55143761
  lat: 46.92155955
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000819ab56f496358c0b7e22c36f7754740ce1d58e9496358c004dc9843f7754740f2800de3496358c046274badf7754740cd5c3bac4b6358c0934ec9def775474062612de34b6358c01825e82ff475474038b1d1834c6358c0b91caf40f4754740c166ca984c6358c0f50c86dff275474045db8c2e4a6358c0722e6a9cf275474051b758f6496358c04c8e965ef67547400434b67c496358c0ff942a51f6754740819ab56f496358c0b7e22c36f7754740
  bbox:
  - -97.5515501
  - 46.9214664
  - -97.5513572
  - 46.9216269
publishable: false
---

# 96000311 — Old Stone Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1885-86 Old Stone Church: one-story uncut mortared fieldstone, fieldstone foundation, steeply pitched gable roof, pointed-arch side windows, gabled entry porch, tall lancet windows in gable end; photo viewed.

Chosen GERS `5b9f6b88-1ca1-48c2-afbd-94ffdcabb6cf` v1, area 164.0m2, sources ['OpenStreetMap'].
Identity: certain: point-in footprint, score 90. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.55143761, 46.92155955), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.0m, total 8.6m. Front face: S.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 3.4: "Uncut fieldstone texture and tall lancet gable windows not legible; openings X-triangulated." Stage-5 fix in `sculpt.py` `refine()`: darker uncut-fieldstone wall tone, paired tall lancet windows in both gable ends, corner quoins, regular side lancets, and porch-gable cross. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
