---
nrhp_ref: '95000468'
name: St. Michael's Hospital and Nurses' Residence
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 813 Lewis Blvd.
gers_id: 50370b4c-d597-4a6c-b538-78df2749313e
status: finished
held_reason: null
lon: -97.03972877
lat: 47.93239625
eave_height_m: 12.5
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000468.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000468.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000468
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.03972877
  lat: 47.93239625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000a8dab80f8a4258c098f6724463f74740b3f5679a8b4258c08c90701063f7474012fea0898b4258c03f83972a62f7474047f7bd978c4258c03f55850662f74740719010e58b4258c0fc56467e58f74740ff756eda8c4258c050278f5d58f74740fa2b64ae8c4258c07593180456f747402893bf208e4258c0bc2b71d355f7474058bb37d08d4258c08910b28751f747409f64613e8f4258c0d0a80a5751f74740991a57128f4258c0ded2c5014ff747408a65e9f9894258c00d3dbdad4ff747400d2dfc2a8a4258c0d6ef784952f747407e479e35894258c0ee5f596952f74740ba1a344f894258c0c9b150c653f74740e39645178a4258c02ebf78ab53f747400d44053d8a4258c0283e88ae55f74740660234008a4258c063fa14b655f74740bf33901d8a4258c02133614557f74740e399e150894258c050e50f6157f747404ff11362894258c0af2fc84c58f747403d169117884258c0eb19677858f74740ae13f29c884258c09f4f89905ff7474031db04ce884258c0f952d3895ff7474025ff3806894258c0c894b48762f74740d1425dff894258c01b65fd6662f74740a8dab80f8a4258c098f6724463f74740
  bbox:
  - -97.0399929
  - 47.9320986
  - -97.0395564
  - 47.9327169
publishable: true
---

# 95000468 — St. Michael's Hospital and Nurses' Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

St Michael's Hospital/Nurses Residence Classical Revival brick stone trim, 3 stories over raised basement, hipped roof dormers pedimented centre, symmetrical; photo viewed, hospital modelled.

Chosen GERS `50370b4c-d597-4a6c-b538-78df2749313e` v5, area 1160.8m2, score 39.0, dist 1.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 1.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03972877, 47.93239625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.5m, total 16.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.9: "Long hipped hospital mass reads, but dormers, pedimented centre and cupola absent; windows tiny columns and brick palette is tan." Stage-5 fix in `sculpt.py` `refine()`: wall palette corrected from tan to brick red, invented porch canopy replaced by a small portico, pedimented centre projection with cupola, six dormers, and three regular rows of larger windows (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
