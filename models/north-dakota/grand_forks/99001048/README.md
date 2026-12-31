---
nrhp_ref: '99001048'
name: Metropolitan Opera House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 116 S. Third St.
gers_id: ac091d24-b39d-4902-9d95-f17b880ef50f
status: finished
held_reason: null
lon: -97.02881385
lat: 47.92373852
eave_height_m: 13.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001048
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.02881385
  lat: 47.92373852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b1694a57d54158c0a01bf56b46f6474078f98cfada4158c0d51f065f3df64740b39b74b6db4158c02e37bd303ef647406529a3dbdc4158c00562235a3cf64740cb0ef10fdb4158c03562c1583af64740d289a999da4158c09a8356163bf6474003a4ece3d74158c0d146640e38f647402d4377a4d54158c082f9d0aa3bf64740e7de686cd44158c0a7a7d94d3af647400707205ad04158c086a460d740f64740b1694a57d54158c0a01bf56b46f64740
  bbox:
  - -97.0291051
  - 47.9235857
  - -97.0283418
  - 47.9240241
publishable: true
---

# 99001048 — Metropolitan Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Metropolitan Opera House 3-story Richardsonian Romanesque 75x152ft Portage brownstone and tan Roman brick, arched openings parapet; text read.

Chosen GERS `ac091d24-b39d-4902-9d95-f17b880ef50f` v2, area 1269.8m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02881385, 47.92373852), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.0m, total 14.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.0: "Long opera-house block reads, but corner turret, large arched entrance/openings and parapet detail absent; windows tiny." Stage-5 fix in `sculpt.py` `refine()`: corner turret with conical cap, large arched entrance and ground openings, two regular rows of larger arched upper windows on front and end, brownstone base and projecting parapet cornice. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
