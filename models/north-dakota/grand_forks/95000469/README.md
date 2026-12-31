---
nrhp_ref: '95000469'
name: Beare, Harriet and Thomas, House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 420 Reeves Dr.
gers_id: d723b1a9-f4a0-4142-baaf-dbec50f7a110
status: finished
held_reason: null
lon: -97.02721996
lat: 47.91765607
eave_height_m: 7.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000469
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.02721996
  lat: 47.91765607
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000caed4dc2bb4158c01b15939279f54740c327428fbd4158c057d11f9a79f547400a05b694bd4158c08242983677f5474092521a7bc04158c0a5bc564277f547406eef6481c04158c07da53d6f74f547400356b373bf4158c00028356a74f54740c2943776bf4158c0bff6274c73f547403a47d38fbc4158c09b7c694073f547407c084f8dbc4158c0837c1a4174f54740ed670ccebb4158c0307ebf3d74f54740caed4dc2bb4158c01b15939279f54740
  bbox:
  - -97.0273746
  - 47.9175797
  - -97.0270849
  - 47.9177735
publishable: true
---

# 95000469 — Beare, Harriet and Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story Queen Anne Beare House frame light siding, rounded turrets conical roofs front corners, classical porch and porte-cochere; photo viewed.

Chosen GERS `d723b1a9-f4a0-4142-baaf-dbec50f7a110` v4, area 323.8m2, score 32.6, dist 7.4m, sources ['Microsoft ML Buildings'], evidence ['dist 7.4m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02721996, 47.91765607), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 12.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.3: "Conical turrets and porte-cochere canopy read, but Queen Anne gables flattened into hip roof and windows sparse X." Stage-5 fix in `sculpt.py` `refine()`: two Queen Anne front cross-gables over the hip roof, larger regular sash, wraparound porch with hipped roof/columns/rail and a porte-cochere extension beside the existing conical turrets (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
