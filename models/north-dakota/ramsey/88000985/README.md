---
nrhp_ref: '88000985'
name: Newport Apartments
state: north-dakota
county: Ramsey
city: Devils Lake
address: 601 Seventh St.
gers_id: d53625ac-77bc-4748-839d-8b3e6d94e79d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Brick/corner piers/gabled
  parapet/canopy present but diamond frieze and battered entry surround still small.
lon: -98.85701725555556
lat: 48.115110344444446
eave_height_m: 9.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000985
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Brick/corner piers/gabled
    parapet/canopy present but diamond frieze and battered entry surround still small.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.85701725555556
  lat: 48.115110344444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000000fc5d3e1d7b658c0877f2260be0e4840e5b8533ad8b658c01c3ff960be0e4840f1d93a38d8b658c068d608b3bf0e484061ff756edab658c00fd3beb9bf0e484055de8e70dab658c02d7cd866be0e48401fc830dddab658c057fb8568be0e4840a26131eadab658c0fc581c29b60e48401ae0826cd9b658c0149bea24b60e4840925ed4eed7b658c02cddb820b60e48400fc5d3e1d7b658c0877f2260be0e4840
  bbox:
  - -98.8571115
  - 48.1149331
  - -98.8569264
  - 48.115226
publishable: false
---

# 88000985 — Newport Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Newport Apartments 1929 Craftsman/commercial brick, rectangular 3 floors 2.5 stories raised basement, approx 50x140ft, faces south, central front entrance double doors battered gabled limestone surround, original metal canopy chains, green/yellow stained-glass Newport transom (sign board only), diamond-pattern brick frieze below parapet, parapet raised corner piers slightly gabled raised center. Section 7 read; Photos PDF fetched.

Chosen GERS `d53625ac-77bc-4748-839d-8b3e6d94e79d` v2, score 0.0, dist 989.8m,
area 421.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: 421m2 15x32m footprint at 601 7th St/6th Ave NE corner; GIS point ~1km east, top candidate rejected; held.
Status: held pending judge. Held: reassignment at true address (GIS longitude wrong), held.
Anchor = footprint ring vertex-mean (-98.85701725555556, 48.115110344444446), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.8m, total 10.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Raised corner piers/gabled center parapet, diamond brick frieze, battered limestone entry surround and canopy weak; brick beige. Stage-5 fix: brick via baseColorFactor, raised corner piers with pyramidal caps, gabled centre parapet, diamond-pattern frieze row, battered limestone entry surround and metal canopy on slender supports. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
