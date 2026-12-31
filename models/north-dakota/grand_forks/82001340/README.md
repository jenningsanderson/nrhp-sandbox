---
nrhp_ref: '82001340'
name: Telephone Co. Building
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 24 N. 4th St.
gers_id: 958654f2-f62e-4bf2-a2d2-846e3cd5e6bf
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall narrow windows
  overlap into irregular cross/double shapes on the main face; opposite side sparse.
lon: -97.03234725
lat: 47.92520208
eave_height_m: 8.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001340
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Tall narrow windows
    overlap into irregular cross/double shapes on the main face; opposite side sparse.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.03234725
  lat: 47.92520208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000045132862114258c06dea97e370f64740372becb3144258c08858b3846bf64740855b3e92124258c0c4060b2769f6474093437a400f4258c03f58c6866ef6474045132862114258c06dea97e370f64740
  bbox:
  - -97.0325136
  - 47.925084
  - -97.0321809
  - 47.9253201
publishable: false
---

# 82001340 — Telephone Co. Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story Telephone Co Building commercial vernacular classical detail, brick painted light, flat roof, tall narrow windows 6 bays side, cornice; photo viewed.

Chosen GERS `958654f2-f62e-4bf2-a2d2-846e3cd5e6bf` v2, area 298.6m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03234725, 47.92520208), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 8.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.9: "Tall narrow 6-bay windows and strong cornice are absent; only a few sparse square X openings on a long blank wall." Stage-5 fix in `sculpt.py` `refine()`: six bays of tall narrow rectangular windows on both floors between piers, central entrance, and a strong projecting cornice with brackets (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
