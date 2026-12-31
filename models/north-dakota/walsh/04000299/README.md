---
nrhp_ref: 04000299
name: Strand Theatre
state: north-dakota
county: Walsh
city: Grafton
address: 618 Hill Ave.
gers_id: 2f08fc41-50a8-4cd5-b7df-66130452cfbb
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Marquee/attraction
  board/ticket booth added on far facade but porcelain-panel west front and six doors barely legible in
  render; long walls plain.
lon: -97.41074499999999
lat: 48.41814184
eave_height_m: 9.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000299
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Marquee/attraction
    board/ticket booth added on far facade but porcelain-panel west front and six doors barely legible
    in render; long walls plain.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.41074499999999
  lat: 48.41814184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000fa38e4b0455a58c0c1fae4cd863548401c03571e495a58c0c1fae4cd86354840c0046edd4d5a58c0c1fae4cd86354840c0046edd4d5a58c06f641ef983354840fa38e4b0455a58c06f641ef983354840fa38e4b0455a58c0c1fae4cd86354840
  bbox:
  - -97.4110025
  - 48.41809
  - -97.4105036
  - 48.4181764
publishable: false
---

# 04000299 — Strand Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Art Moderne 3-story theatre 1946-47, L plan 34x131.5ft lobby/auditorium plus 16x40ft boiler/apartment wing at SE; flat roof coped parapets; stucco brick N/S/E walls; west facade porcelain-enameled steel panels, marquee with attraction board, curved ticket booth, poster frames, six entry doors, horizontal louvers. Section 7 read; Photos PDF fetched.

Chosen GERS `2f08fc41-50a8-4cd5-b7df-66130452cfbb` v1, score 56.8, dist 3.8m,
area 354.6m2, sources ['OpenStreetMap']. Identity: reassigned: named Strand Twin Theatres footprint 355m2 dist 3.7m score 57; top candidate is 37x5m facade strip, rejected; held.
Status: held pending judge. Held: named reassignment (facade-strip top candidate rejected), held.
Anchor = footprint ring vertex-mean (-97.41074499999999, 48.41814184), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 10.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: West porcelain-panel facade, large marquee/attraction board, curved ticket booth and six doors are essentially missing (tiny red marquee). Stage-5 fix: porcelain-panel facade with panel joints, large projecting marquee and attraction board, vertical sign blade, curved ticket booth, poster frames and six entry doors. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
