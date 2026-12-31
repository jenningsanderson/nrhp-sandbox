---
nrhp_ref: '100005265'
name: Wilder Elementary School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 1009 North 3rd St.
gers_id: e285c557-f9f6-42e7-a1f3-198a2dc8b74e
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Front ribbon/entrance
  reads, but identity split vs named Wilder School footprint 100m west unresolved.
lon: -97.043277375
lat: 47.932927025
eave_height_m: 4.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005265
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Front ribbon/entrance
    reads, but identity split vs named Wilder School footprint 100m west unresolved.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.043277375
  lat: 47.932927025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000011a38c5dc74258c09e4c929d6df747402d7f19e7ca4258c0e3dd36f867f7474024175234c54258c01b51908e61f74740d3ce7a42c04258c017618a7269f747400dc74ed3c24258c04cb093556cf747405b61fa5ec34258c0a59f70766bf74740ddc6b0d4c44258c0ec8db51a6df74740c5984fb1c54258c052fd39bb6bf7474011a38c5dc74258c09e4c929d6df74740
  bbox:
  - -97.0436342
  - 47.9326647
  - -97.0429846
  - 47.9330327
publishable: false
---

# 100005265 — Wilder Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS: one-story brick flat-roof elementary school. Nomination PDFs placeholders - substitute evidence labelled.

Chosen GERS `e285c557-f9f6-42e7-a1f3-198a2dc8b74e` v1, area 1053.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: point-in 1053.5m2 footprint at 1009 N. 3rd St.; named Wilder School 2249.4m2 footprint 100.2m west flagged as rival/addition. Status: held pending judge — point-in footprint chosen over named 'Wilder School' footprint 100m west; identity split unresolved.
Anchor = footprint ring vertex-mean (-97.0432773750, 47.9329270250), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.4m, total 5.0m. Principal footprint frame 49.62 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.6: "Identity split unresolved: point-in footprint chosen over named Wilder School footprint 100m west; model generic." Stage-5 fix in `sculpt.py` `refine()`: S classroom ribbon with piers and projecting glazed entrance/canopy (rival named-footprint identity split unresolved, still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
