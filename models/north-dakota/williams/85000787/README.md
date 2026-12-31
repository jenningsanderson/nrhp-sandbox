---
nrhp_ref: '85000787'
name: Old Armory
state: north-dakota
county: Williams
city: Williston
address: 320 1st Ave., E.
gers_id: 3a69b749-4be5-4715-8b77-cd9b8c806244
status: finished
held_reason: null
lon: -103.62014805
lat: 48.14752744166666
eave_height_m: 9.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000787
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.62014805
  lat: 48.14752744166666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c9c79349b2e759c0f216fec2e11248400affd8dab1e759c0572426a8e1124840b78d507db1e759c08fd3c6c7dd124840c7cfebf4a8e759c0349c3237df1248408093b76da9e759c03e1e9f35e41248407c5e961bb1e759c02d431cebe2124840644ada43b1e759c0980d7c56e3124840281884a8b1e759c068e503a7e3124840e0db4f21b2e759c0cdf22b8ce31248406f096586b2e759c04a141049e312484051f0b9b8b2e759c0f75d6cb5e21248405dfa97a4b2e759c0c2ee8513e2124840c9c79349b2e759c0f216fec2e1124840
  bbox:
  - -103.6202833
  - 48.1473932
  - -103.6196873
  - 48.1475894
publishable: true
---

# 85000787 — Old Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1915-16 solid brick armory 50x130ft two stories+basement, castle antecedents, two brick shades, prominent round turret NW corner, concrete west entrance, enlarged piers, semicircular arches over entrances/windows, crenelated parapet removed, 18-pane auditorium windows sides, 12-pane front/turret. Photo viewed.

Chosen GERS `3a69b749-4be5-4715-8b77-cd9b8c806244` v2, score 90.0, dist 0.0m,
area 694.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint score 90, outline incl. turret fits 50x130ft.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.62014805, 48.14752744166666), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.6m, total 11.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

NW turret raised with cap band/cone and arched 12-pane windows at three levels; tall arched 18-pane auditorium windows on both sides in a regular rhythm with brick piers between, arched main entrance and entablature band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
