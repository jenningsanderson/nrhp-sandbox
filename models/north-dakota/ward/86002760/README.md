---
nrhp_ref: '86002760'
name: Glick, Levi, Round Barn
state: north-dakota
county: Ward
city: Surrey
address: ND 38
gers_id: 16a45da2-f534-4e5c-8bca-8267e5333c78
status: finished
held_reason: null
lon: -101.17202345454547
lat: 48.224614045454544
eave_height_m: 5.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002760.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002760.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002760
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 4
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -101.17202345454547
  lat: 48.224614045454544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000dcc7c0f0004b59c08723fe17be1c484088c965ed004b59c06fe12f1cbe1c4840fa563552004b59c0c768780ec01c484088c965ed004b59c0b5af9701c21c48405eff6442024b59c0904946cec21c4840d58e8763024b59c0bac8f3cfc21c48402254a9d9034b59c0b5af9701c21c4840f2875572044b59c0df066b52c01c4840e6666e74044b59c0c768780ec01c48402254a9d9034b59c06fe12f1cbe1c4840d58e8763024b59c06ac8d34dbd1c4840dcc7c0f0004b59c08723fe17be1c4840
  bbox:
  - -101.1721469
  - 48.2245271
  - -101.1718946
  - 48.2246952
publishable: true
---

# 86002760 — Glick, Levi, Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Levi Glick Round Barn 1923 masonry blue-glazed clay tile, 60ft diameter, interior concrete stave silo projecting through roof center as cap, parabolic/hemispherical arched roof replaced lower 1949, glass-block windows replacing 2/2, ventilation holes, 10x18ft brick milkhouse addition NW metal siding. Section 7 read; Photos PDF fetched.

Chosen GERS `16a45da2-f534-4e5c-8bca-8267e5333c78` v1, score 0.0, dist 31.8m,
area 247.8m2, sources ['OpenStreetMap']. Identity: reassigned: 248m2 20x19m outline at nomination coords matches 60ft-diameter round barn; smaller fragments rejected; held.
Status: held pending judge. Held: reassignment by round 60ft plan (fragment candidates rejected), held.
Anchor = footprint ring vertex-mean (-101.17202345454547, 48.224614045454544), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.5m, total 10.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Parabolic/hemispherical dome renders conical; blue-glazed tile beige, glass-block windows/vents absent, stray frame at eave. Stage-5 fix: blue-glazed tile via baseColorFactor, stepped parabolic/hemispherical dome profile replacing cone, glass-block windows and vent discs around drum, stray eave frame band removed. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
