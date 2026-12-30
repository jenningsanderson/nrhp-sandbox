---
nrhp_ref: 08000679
name: Westminster Presbyterian Church
state: north-dakota
county: Ramsey
city: Devils Lake
address: 501 5th St. NE.
gers_id: c94e1ae9-51af-4d65-93ba-2ed616f267b8
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Crenellated tower
  and brick now read; large arched stained-glass facade window on far side weak.
lon: -98.85858465
lat: 48.11312135
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000679
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Crenellated tower
    and brick now read; large arched stained-glass facade window on far side weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.85858465
  lat: 48.11312135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000558e249cf1b658c048e3ab787e0e484006442d72f4b658c0849f38807e0e48402abeeb7df4b658c070d7a60c770e48407808e3a7f1b658c0341b1a05770e4840558e249cf1b658c048e3ab787e0e4840
  bbox:
  - -98.8586726
  - 48.1130072
  - -98.8584967
  - 48.1132355
publishable: false
---

# 08000679 — Westminster Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Westminster Presbyterian 1915 brick church limestone trim, 43ft front/49ft rear x 86ft long, sanctuary+entry tower+north offices, charcoal rusticated base below stone water table, lighter Flemish-bond upper brick red stretchers/charcoal headers, 2.5-story dominated by 3-story 12x12ft bell tower SW corner with buttresses stone caps, arched main entrance double doors stained-glass half-circle transom, faces south. Photos placeholder; figures in Text PDF. Section 7 read.

Chosen GERS `c94e1ae9-51af-4d65-93ba-2ed616f267b8` v2, score 0.0, dist 190.9m,
area 323.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: 323m2 14x26m footprint at 501 5th St NE matches 43x86ft church; top candidate is Lake Region Public Library, rejected; held.
Status: held pending judge. Held: reassignment at true address (library top candidate rejected), held.
Anchor = footprint ring vertex-mean (-98.85858465, 48.11312135), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 11.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Three-story SW bell tower renders small with pyramidal cap vs tall crenellated square tower; brick beige, arched stained-glass facade weak. Photos placeholder, figures in Text PDF. Stage-5 fix: brick via baseColorFactor, pyramidal cap replaced by crenellated square tower top with stone coping, large arched stained-glass facade window and rusticated base below stone water table. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
