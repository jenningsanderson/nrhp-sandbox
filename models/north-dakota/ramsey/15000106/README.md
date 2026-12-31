---
nrhp_ref: '15000106'
name: St. Olaf Lutheran Church
state: north-dakota
county: Ramsey
city: Devils Lake
address: 601 6th St., NE.
gers_id: e1e7b844-401b-43d1-8009-f8df7c00fb3d
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Tall copper spire/brick/stair
  now read; cruciform steep roof planes remain chaotic with red undersides.
lon: -98.85692797
lat: 48.11402108
eave_height_m: 8.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000106
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Tall copper spire/brick/stair
    now read; cruciform steep roof planes remain chaotic with red undersides.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -98.85692797
  lat: 48.11402108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000005b3f803d4b658c08af89859950e484064bb31f3d3b658c0c6bd9e54a00e4840131d1373dab658c090341367a00e48408a952c82dab658c036f405e3960e48407f32c687d9b658c077b581e0960e4840a9b17389d9b658c0e38519bf950e484097bfe72cd8b658c0fbc7e7ba950e4840a3e0ce2ad8b658c024b726dd960e4840c746205ed7b658c06578a2da960e48408685a460d7b658c0ef33d362950e484005b3f803d4b658c08af89859950e4840
  bbox:
  - -98.8570867
  - 48.1139328
  - -98.8566864
  - 48.1142701
publishable: false
---

# 15000106 — St. Olaf Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

St Olaf Lutheran 1930 Late Gothic Revival brick limestone trim, cruciform 60x115ft plus 16ft front stairs, main body 41ft wide, floor 7ft above grade, pointed-arch stained glass, steeply pitched 10/12 roof, spire copper, stair tower SW corner, faces south. 1954/1987 east additions excluded. Photos placeholder; figures in Text PDF. Section 7 read.

Chosen GERS `e1e7b844-401b-43d1-8009-f8df7c00fb3d` v2, score 90.0, dist 0.0m,
area 1052.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: point-in score 90 but 1053m2 outline includes east additions; cruciform 1930 church modeled in west portion, held.
Status: held pending judge. Held: point-in but merged with 1954/1987 additions; 1930 church modeled, held.
Anchor = footprint ring vertex-mean (-98.85692797, 48.11402108), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.5m, total 14.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Tall copper spire/stair tower reduced to tiny cap and floating cross; cruciform steep roof confused, brick beige. Photos placeholder, figures in Text PDF. Stage-5 fix: brick via baseColorFactor, tall narrow copper spire with lantern stage replacing tiny cap, anchored cross, stair-tower buttresses, raised-floor band and monumental stair. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
