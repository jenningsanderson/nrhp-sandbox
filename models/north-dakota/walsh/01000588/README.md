---
nrhp_ref: 01000588
name: State Bank of Edinburg
state: north-dakota
county: Walsh
city: Edinburg
address: 300 Main Ave.
gers_id: 25829689-a474-49ad-9b06-009b97e981fd
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Red brick/parapet/pilasters
  now present but raised centre parapet and semicircular-arch facade still small at render scale; side
  arched windows irregular.
lon: -97.86432400000001
lat: 48.4959633
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000588
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Red brick/parapet/pilasters
    now present but raised centre parapet and semicircular-arch facade still small at render scale; side
    arched windows irregular.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.86432400000001
  lat: 48.4959633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000042c01028517758c03c4f97207e3f48403b70ce88527758c0447a9b487a3f4840add22703517758c0ec34d252793f4840b4226aa24f7758c0e409ce2a7d3f484042c01028517758c03c4f97207e3f4840
  bbox:
  - -97.8644125
  - 48.49589
  - -97.8642355
  - 48.4960366
publishable: false
---

# 01000588 — State Bank of Edinburg

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Romanesque 1-story red-brick (front/NW) and beige-brick (SE) bank c.1900, 48x24ft, stone foundation, decorative cornice and parapet with recessed panels, raised center parapet with stone cap, brick pilasters with stone caps, semicircular-arched door/window openings, stepped SE parapet, rear chimney in parapet. Section 7 read; Photos PDF fetched.

Chosen GERS `25829689-a474-49ad-9b06-009b97e981fd` v4, score 90.0, dist 0.0m,
area 109.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in footprint score 90; 48x24ft plan matches 110m2 outline.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.86432400000001, 48.4959633), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Raised center parapet, decorative cornice/panels, pilasters and semicircular-arch facade are not legible; walls render beige, not red/beige brick. Stage-5 fix: raised centre parapet with stone cap, recessed parapet panels, capped pilasters, dentil cornice brackets and semicircular arch over entry; red brick now renders via wall baseColorFactor. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
