---
nrhp_ref: '94000220'
name: Pisek School
state: north-dakota
county: Walsh
city: Pisek
address: E end of Main St. at Lovick Ave.
gers_id: 68cb23bb-52b9-43be-b6bf-5cf61cced660
status: finished
held_reason: null
lon: -97.70619397499999
lat: 48.31022975
eave_height_m: 9.8
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000220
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
  lon: -97.70619397499999
  lat: 48.31022975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000882359d1306d58c007cd53c2b827484068a219d5336d58c0a79608afb827484080cddebe336d58c004b23275b22748406aae89bb306d58c063e87d88b2274840882359d1306d58c007cd53c2b8274840
  bbox:
  - -97.7062886
  - 48.3101336
  - -97.7060994
  - 48.3103259
publishable: true
---

# 94000220 — Pisek School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Pisek School 1913 Classical Revival, raised basement+2 floors+high attic under bell-cast deck roof, red pressed brick, poured concrete foundation, Bedford limestone trim/banding, symmetrical west facade 3 bays with projecting central entrance bay and fully pedimented gable, double doors with sidelights, grouped triple windows with continuous limestone sills, wide frieze/eaves with consoles, hipped dormers west/north/south/east, rear exit. Section 7 read; Photos PDF fetched.

Chosen GERS `68cb23bb-52b9-43be-b6bf-5cf61cced660` v1, score 90.0, dist 0.0m,
area 288.2m2, sources ['OpenStreetMap']. Identity: certain: point-in footprint score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.70619397499999, 48.31022975), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.8m, total 13.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Bell tower/cupola in NPS photo absent; pedimented central bay, limestone banding and red pressed brick (beige) weak. Stage-5 fix: red pressed brick via baseColorFactor, bell cupola with arched openings and pyramidal cap on deck roof, limestone banding at each floor, eave consoles and pedimented central bay columns. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
