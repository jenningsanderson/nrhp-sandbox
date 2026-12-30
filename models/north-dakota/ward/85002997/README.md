---
nrhp_ref: '85002997'
name: Ward County Courthouse
state: north-dakota
county: Ward
city: Minot
address: 315 Third St. SE
gers_id: 1c18b9bb-9ef5-4a5b-a2f8-d3318ee8847b
status: finished
held_reason: null
lon: -101.2879115875
lat: 48.233061075
eave_height_m: 14.5
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002997
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -101.2879115875
  lat: 48.233061075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a8a624eb705259c05b423ee8d91d4840916456ef705259c04a1cc3adcc1d4840ffea71df6a5259c0f71d68aacc1d48400b0c59dd6a5259c0a63a2ef4d21d48400b0c59dd6a5259c03ae05fa9d31d4840172d40db6a5259c00844e3e4d91d48400976b28a6d5259c031c390e6d91d4840f735374b6e5259c031c390e6d91d4840a8a624eb705259c05b423ee8d91d4840
  bbox:
  - -101.288143
  - 48.2328084
  - -101.287772
  - 48.2332125
publishable: true
---

# 85002997 — Ward County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Ward County Courthouse 1929-30 Art Deco, 3 stories+basement+attic, 93x149ft essentially rectangular flat roof, Bedford limestone clay tile/steel, cut-stone spandrels medallions main-second, bronze chevron spandrels second-third, stylized vertical piers corner pier summit designs, frieze inscriptions (sign board only), terraced entrance steps. 1983 jail/skywalk excluded. Section 7 read; Photos PDF fetched.

Chosen GERS `1c18b9bb-9ef5-4a5b-a2f8-d3318ee8847b` v2, score 115.0, dist 0.0m,
area 1233.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in named Ward County Courthouse score 115; 93x149ft matches 1234m2.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-101.2879115875, 48.233061075), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 14.5m, total 15.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Stylized vertical/corner piers, cut-stone/bronze spandrels, medallions and terraced entrance weak. Stage-5 fix: limestone via baseColorFactor, raised corner piers with summit caps, cut-stone/bronze spandrel panels, medallion discs and terraced entrance platforms with broad steps. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
