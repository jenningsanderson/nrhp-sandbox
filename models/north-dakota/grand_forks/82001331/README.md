---
nrhp_ref: '82001331'
name: Masonic Temple
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 413-421 Bruce Ave.
gers_id: e869c330-afc5-4be4-8396-c817d2f05f3d
status: finished
held_reason: null
lon: -97.02893445
lat: 47.92195402
eave_height_m: 12.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001331
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.02893445
  lat: 47.92195402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f2727dc4d44158c07c77d09101f647406cec12d5db4158c0dd94f25a09f6474034ca445bdf4158c01cf3959b03f64740bb50af4ad84158c050954ad3fbf54740f2727dc4d44158c07c77d09101f64740
  bbox:
  - -97.0292576
  - 47.9217476
  - -97.0286113
  - 47.9221605
publishable: true
---

# 82001331 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

1913 Renaissance Revival Masonic Temple, 4 stories, brick with stone detailing, metal cornice, front 5 bays side 9-10 bays divided by Tuscan pilasters, granite foundation; photo viewed.

Chosen GERS `e869c330-afc5-4be4-8396-c817d2f05f3d` v1, area 1052.7m2, score 108.4, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.74 'Masonic Lodge: Kem-Temple'"].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02893445, 47.92195402), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 13.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.9: "Squat cube under a dark roof slab; Tuscan pilasters, metal cornice and 5-bay front do not read, and arched X-windows replace rectangular sash." Stage-5 fix in `sculpt.py` `refine()`: Tuscan pilasters dividing the 10-bay long side and 5-bay end, larger regular rectangular sash on both, projecting metal cornice with brackets and granite-toned base (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
