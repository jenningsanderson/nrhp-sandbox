---
nrhp_ref: '92000035'
name: Washington School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 422 N. Sixth St.
gers_id: 5e24af8e-8b33-497a-9045-bec46b7d0fbd
status: finished
held_reason: null
lon: -97.03890277
lat: 47.9262827
eave_height_m: 10.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000035
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.03890277
  lat: 47.9262827
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a2bb7f877d4258c00ce2a8818bf647407a79f0c9794258c05667107a91f6474019c16b3c7d4258c0b477465b95f647400b6366fa804258c069f2de628ff64740a2bb7f877d4258c00ce2a8818bf64740
  bbox:
  - -97.0391222
  - 47.9261324
  - -97.0386834
  - 47.926433
publishable: true
---

# 92000035 — Washington School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Washington School 2 stories over raised basement Classical Revival brick cast stone 69x86.5ft, jack-arch lintels, metal cornice, balustraded parapet cartouche, entrance porch; text read.

Chosen GERS `5e24af8e-8b33-497a-9045-bec46b7d0fbd` v2, area 543.1m2, score 88.2, dist 0.7m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 0.7m', 'polygon-overlap 1.00', "name-sim 0.76 'Washington School Apartments'"].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03890277, 47.9262827), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 11.3m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.3: "School mass and 3 window rows read, but entrance porch, balustraded parapet/cartouche and cornice weak; arched X vs rectangular sash." Stage-5 fix in `sculpt.py` `refine()`: columned entrance porch with pediment, three regular rows of larger rectangular sash, projecting metal cornice, balustraded parapet and central cartouche panel (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
