---
nrhp_ref: '13000863'
name: Edinburg WPA Auditorium
state: north-dakota
county: Walsh
city: Edinburg
address: 67 Main St.
gers_id: 63f05c42-bbab-4ad5-a9d5-8506a2bc7065
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stepped pylons/raised
  centre/stair now read, but roof still renders hip-like rather than flat Art Deco slab.
lon: -97.863788925
lat: 48.4964943
eave_height_m: 7.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000863
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stepped pylons/raised
    centre/stair now read, but roof still renders hip-like rather than flat Art Deco slab.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.863788925
  lat: 48.4964943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000006d09442457758c0d580f7448d3f484093bdef294a7758c081762c5b903f4840e542e55f4b7758c0aca525fb8c3f484023b5f578467758c001b0f0e4893f484006d09442457758c0d580f7448d3f4840
  bbox:
  - -97.8639755
  - 48.4963957
  - -97.8636023
  - 48.4965929
publishable: false
---

# 13000863 — Edinburg WPA Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Edinburg WPA Auditorium Art Deco/Moderne, 100x40ft with center projection on main facade, cement stucco over wood studs simulating monumental concrete, concrete/rubble fieldstone foundation visible at entrance, longspan truss roof, raised main floor 7ft above sidewalk, former monumental exterior stair removed c.1990. Photos placeholder; figures in Text PDF. Section 7 read.

Chosen GERS `63f05c42-bbab-4ad5-a9d5-8506a2bc7065` v1, score 28.6, dist 11.4m,
area 310.4m2, sources ['OpenStreetMap']. Identity: assumptive: nearest footprint 11.4m score 28.6, 100x40ft auditorium in outline; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-97.863788925, 48.4964943), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 10.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Hip-like roof and weak center projection vs flat-roof Art Deco facade with stepped pylons; raised floor/stair absent. Photos placeholder, photos in Text PDF. Stage-5 fix: flat roof replacing hip-like gable, stepped Art Deco pylons, raised centre projection with tall window, monumental entrance stair and fieldstone raised-floor band. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
