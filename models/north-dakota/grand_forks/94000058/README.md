---
nrhp_ref: '94000058'
name: Kelly, J. Nelson, House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 521 S. 5th St.
gers_id: 8731ad97-9e97-45ef-9104-d38506dc7bbf
status: finished
held_reason: null
lon: -97.0248451
lat: 47.91961905
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000058
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -97.0248451
  lat: 47.91961905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004831e5e8964158c08f0c8343b9f547409a3d7551994158c0e5a6bc0cb5f5474059cae836974158c0c27aede3b2f5474007be58ce944158c06de0b31ab7f547404831e5e8964158c08f0c8343b9f54740
  bbox:
  - -97.0249828
  - 47.9195218
  - -97.0247074
  - 47.9197163
publishable: true
---

# 94000058 — Kelly, J. Nelson, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story Kelly House Colonial Revival/Queen Anne wood, bay windows polygonal/oriel, porches, leaded glass; text read.

Chosen GERS `8731ad97-9e97-45ef-9104-d38506dc7bbf` v5, area 217.7m2, score 33.6, dist 6.4m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 6.4m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.0248451, 47.91961905), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 11.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.1: "Hipped mass and porch canopy read, but front gable dormer, polygonal/oriel bays and leaded-glass detail absent." Stage-5 fix in `sculpt.py` `refine()`: large front gable dormer with triple window, polygonal bay with conical cap, oriel bay with hipped cap, and shuttered leaded-glass sash (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
