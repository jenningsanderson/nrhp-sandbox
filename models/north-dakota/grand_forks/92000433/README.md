---
nrhp_ref: '92000433'
name: North Dakota Mill and Elevator
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1823 Mill Rd.
gers_id: f86124dd-89cb-4428-b4a8-2fbb77dc37d9
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; 11-building mill
  complex in merged 5551m2 footprint flattened into slabs; silos/office/powerhouse/terminal barely differentiated.
lon: -97.0567016
lat: 47.9393095
eave_height_m: 18.0
total_height_m: 32.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000433
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; 11-building mill
    complex in merged 5551m2 footprint flattened into slabs; silos/office/powerhouse/terminal barely differentiated.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.0567016
  lat: 47.9393095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008b7d13549e4358c087e123624af847401ff5d72bac4358c092e2885a3ff8474035536baba34358c0ef703b342cf84740a1dba6d3954358c0e46fd63b37f847408b7d13549e4358c087e123624af84740
  bbox:
  - -97.0573835
  - 47.938849
  - -97.0560197
  - 47.93977
publishable: false
---

# 92000433 — North Dakota Mill and Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

North Dakota Mill and Elevator 11 connected buildings brick/concrete flat roofs, 3-story office, Romanesque power house arched windows 5-story stack, terminal shaped gables, silos; text read. Merged complex footprint, principal masses modelled.

Chosen GERS `f86124dd-89cb-4428-b4a8-2fbb77dc37d9` v1, area 5551.2m2, score 90.0, dist 0.0m, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: held: 11-building mill complex in merged 5551m2 footprint, principal masses only. Status: held.
Anchor = footprint ring vertex-mean (-97.0567016, 47.9393095), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 18.0m, total 32.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.4: "Silos and stack read, but 11-building mill complex is flattened into merged slabs; office/powerhouse/terminal detail absent." Stage-5 fix in `sculpt.py` `refine()`: merged slabs differentiated into a taller office block with regular windows, powerhouse with five tall arched windows under a gable, terminal block with shaped-gable roof and window rows, and a silo headhouse over the existing silos/stack (11-building merged footprint unchanged, still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
