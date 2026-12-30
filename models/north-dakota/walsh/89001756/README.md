---
nrhp_ref: '89001756'
name: US Post Office--Grafton
state: north-dakota
county: Walsh
city: Grafton
address: 506 S. Griggs Ave.
gers_id: 4ee21633-6450-47d5-ba8f-df2787ac2216
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick colour fixed
  but raised-deck/slate roof still renders overlapping chaotic planes and 12/12 windows sparse.
lon: -97.4123756
lat: 48.419352525
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001756
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick colour fixed
    but raised-deck/slate roof still renders overlapping chaotic planes and 12/12 windows sparse.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.4123756
  lat: 48.419352525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001b7c0679625a58c01180c9d7af354840c03b9e3b665a58c0b87c7fdeaf35484072593b40665a58c0de7eafd7aa354840ce99a37d625a58c0cc41d0d1aa3548401b7c0679625a58c01180c9d7af354840
  bbox:
  - -97.4124909
  - 48.4192755
  - -97.4122603
  - 48.4194296
publishable: false
---

# 89001756 — US Post Office--Grafton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Grafton Post Office 1932 Colonial Revival, 54ft deep x 56ft front, raised deck roof, functionally 2 stories appearing 1-1.5, brick walls slate roof, front projecting portico west, mailing vestibule/loading dock rear east, 12/12 double-hung windows (later aluminum infill), flagpole/lawn corner lot. Section 7 read; Photos PDF fetched.

Chosen GERS `4ee21633-6450-47d5-ba8f-df2787ac2216` v2, score 0.0, dist 16.4m,
area 287.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: 287m2 19x18m footprint matches 54x56ft post office; top 101m2 outline rejected; held.
Status: held pending judge. Held: reassignment by exact 54x56ft size (small top candidate rejected), held.
Anchor = footprint ring vertex-mean (-97.4123756, 48.419352525), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.2m, total 8.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Raised deck/slate roof renders as overlapping chaotic planes; brick walls beige, 12/12 windows sparse. Stage-5 fix: brick via baseColorFactor, chaotic dormer planes removed, clean raised-deck parapet band, regular tall sash rhythm on three elevations and portico entablature. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
