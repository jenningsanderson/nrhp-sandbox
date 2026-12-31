---
nrhp_ref: '87002010'
name: Campbell, Thomas D., House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 2405 Belmont Rd.
gers_id: fb0cdcdd-f2b1-47b4-973f-043ff03a52af
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint 219m2
  vs documented 24x24ft 1.5-story house; model is a large long house with church-tall pointed windows.
lon: -97.02765032
lat: 47.89652573
eave_height_m: 5.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002010.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002010.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002010
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint 219m2
    vs documented 24x24ft 1.5-story house; model is a large long house with church-tall pointed windows.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.02765032
  lat: 47.89652573
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d6485c11c64158c0ea7aa2ebc2f247401dc70f95c64158c0ea7aa2ebc2f247401dc70f95c64158c0625b5029c0f2474047d38f3cc64158c0625b5029c0f2474047d38f3cc64158c0f2ed5d83bef247406c6d2b07c44158c05d2e8782bef247406c6d2b07c44158c0a378f06ec0f247404fcde506c34158c0a378f06ec0f247404fcde506c34158c07f541e38c2f247401398f331c44158c01414f538c2f247401398f331c44158c0d77f42e2c3f24740d6485c11c64158c0d77f42e2c3f24740d6485c11c64158c0ea7aa2ebc2f24740
  bbox:
  - -97.0277455
  - 47.8964389
  - -97.0275285
  - 47.8966029
publishable: false
---

# 87002010 — Campbell, Thomas D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Gothic Revival Campbell House weatherboard wood shingle roof, steep gables, porch; nomination text read, photo distant.

Chosen GERS `fb0cdcdd-f2b1-47b4-973f-043ff03a52af` v2, area 219.3m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02765032, 47.89652573), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.5m, total 9.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.1: "Broad low roof mass with porch canopy; steep Gothic Revival gables do not read against distant photo/text." Stage-5 fix in `sculpt.py` `refine()`: two steep front Gothic cross-gables with pointed-arch windows and gable lights over the broad roof mass, barge trim, and a small entry porch (distant-photo evidence unchanged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
