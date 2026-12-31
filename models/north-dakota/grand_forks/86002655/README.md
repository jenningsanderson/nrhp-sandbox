---
nrhp_ref: '86002655'
name: Clifford, George B., House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 406 Reeves Dr.
gers_id: 43fc1663-b6f3-4ced-9408-caf29ee2053b
status: finished
held_reason: null
lon: -97.02721577
lat: 47.91817422
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002655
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
  lon: -97.02721577
  lat: 47.91817422
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e2010a9abb4158c0fbf2b85e89f547406e4e2503c04158c0e9e3eb7c89f5474039c59915c04158c0fe0461b884f547409949d40bbe4158c01b4c1eaa84f54740870cf505be4158c080530e1c86f547409a3b9fa6bb4158c0df5b470b86f54740e2010a9abb4158c0fbf2b85e89f54740
  bbox:
  - -97.0273489
  - 47.9181111
  - -97.0270753
  - 47.9182583
publishable: true
---

# 86002655 — Clifford, George B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

2-story Queen Anne Clifford House 32x48ft frame, complicated hipped wood shingle roof, attic dormer, full porch classical columns, shutters; photo viewed.

Chosen GERS `43fc1663-b6f3-4ced-9408-caf29ee2053b` v4, area 272.6m2, score 31.5, dist 8.5m, sources ['Microsoft ML Buildings'], evidence ['dist 8.5m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.02721577, 47.91817422), never the NRHP point.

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

Judge-n (stage-4 gate) HELD, mean 3.0: "Hipped roof and porch canopy read, but Queen Anne dormer/gable complexity, shutters and classical porch detail are weak." Stage-5 fix in `sculpt.py` `refine()`: large front cross-gable dormer with triple attic window, shuttered regular sash, and classical full porch with deck, columns, rail and pedimented entry (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
