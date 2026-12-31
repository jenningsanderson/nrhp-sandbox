---
nrhp_ref: '91001906'
name: United Lutheran Church
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 324 Chestnut St.
gers_id: 699389ef-19d9-48b4-9ff8-084a3440db14
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; L-shaped 1885m2
  additions footprint dominates; tower is a boxy slab, not the vertical Art Deco memorial tower.
lon: -97.03071492
lat: 47.91879397
eave_height_m: 9.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001906
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; L-shaped 1885m2
    additions footprint dominates; tower is a boxy slab, not the vertical Art Deco memorial tower.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.03071492
  lat: 47.91879397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b7e22c36f74158c0f07096ed9ef54740b7e22c36f74158c030deea94a2f54740de358d92fc4158c030deea94a2f54740de358d92fc4158c0325de38e92f5474005ae861ff74158c0325de38e92f5474005ae861ff74158c0be19901898f547402b99ad06f24158c0be19901898f547402b99ad06f24158c0f07096ed9ef54740b7e22c36f74158c0f07096ed9ef54740
  bbox:
  - -97.0310408
  - 47.9185351
  - -97.0303971
  - 47.9190241
publishable: false
---

# 91001906 — United Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

United Lutheran Church Art Deco wood/brick flat asphalt roof, L-shaped sanctuary+education wing joined by tower, 1965 additions; text read.

Chosen GERS `699389ef-19d9-48b4-9ff8-084a3440db14` v5, area 1885.2m2, score 29.5, dist 10.5m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 10.5m'].
Identity: held: L-shaped church plus 1965 additions in 1885m2 footprint, tower modelled. Status: held.
Anchor = footprint ring vertex-mean (-97.03071492, 47.91879397), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.0m, total 16.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 1.9: "Art Deco tower and vertical sanctuary collapse into a huge flat pancake; L-shaped additions footprint dominates." Stage-5 fix in `sculpt.py` `refine()`: light stone palette and vertical Art Deco massing raised over the additions footprint: tall sanctuary with seven tall arched windows between fins, 21m tower with vertical slit window and pyramid cap, and a lower education wing with regular windows (L-shaped/additions footprint unchanged, still flagged; accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
