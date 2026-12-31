---
nrhp_ref: '100005262'
name: Valley Junior High School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 2100 5th Ave. North
gers_id: c37d232a-0723-431b-88c0-87d90b4149f7
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; 9958m2 merged/oversize
  footprint incl. later additions still modelled as one historic mass; ribbon does not separate historic
  core.
lon: -97.0564797444
lat: 47.9250853611
eave_height_m: 5.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005262
quality:
  verdict: HELD
  score: 2.4
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; 9958m2 merged/oversize
    footprint incl. later additions still modelled as one historic mass; ribbon does not separate historic
    core.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2
  - 2.5
  - 2.5
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.0564797444
  lat: 47.9250853611
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000231c695faf4358c05c2041f163f64740b2bf4758af4358c026ea605859f64740eeebc039a34358c002147e0459f64740ac2a453ca34358c0d65416855df64740ced435a49b4358c01211a38c5df6474039155fa39b4358c00755b4835bf647409ba26d46974358c05a530f875bf64740dc63e943974358c028582dfa54f647401062c2c38f4358c010165ffe54f64740dac12dc48f4358c0865a2e7656f64740b1d2eea18e4358c01b1a057756f64740db519ca38e4358c006137f1475f64740820cd3ad8d4358c006137f1475f64740820cd3ad8d4358c028f796cd77f64740deffc709934358c028f796cd77f64740deffc709934358c00cea5be674f6474080cc1830924358c00cea5be674f64740564d6b2e924358c07434fdc863f64740655b6155984358c0df7426c863f647408eda0e57984358c0fb8adaa271f64740b900344a974358c0fb8adaa271f647401820764b974358c03bde89fe75f64740cd412b8b9d4358c0e7df2efb75f647406e22e9899d4358c0c0ce4d9b71f6474098bb3bd79c4358c0558e249c71f647405cffaecf9c4358c0021df7f763f64740dcc8867fa24358c0f1df17f263f6474018851387a24358c08b0343b170f64740f784364aa84358c0e4068daa70f647402104e44ba84358c00647c9ab73f647403e59d6a2aa4358c0480845a973f6474014da28a1aa4358c008dd6ffe70f64740e2fec819af4358c08b5f67f970f647408f006e16af4358c0707209d16bf647400e8d823bab4358c0edef11d66bf64740910f7a36ab4358c044de72f563f64740231c695faf4358c05c2041f163f64740
  bbox:
  - -97.0575789
  - 47.9244683
  - -97.0555224
  - 47.9255311
publishable: false
---

# 100005262 — Valley Junior High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS: one-story brick flat-roof junior high. Nomination PDFs placeholders - substitute evidence labelled; replacement school/demolition of existing reported 2024-2026 in search results, footprint may mix old/new.

Chosen GERS `c37d232a-0723-431b-88c0-87d90b4149f7` v2, area 9958.5m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: reassigned: 9978.5m2 school footprint c37d232a 30.9m from point (candidate list house-scale nearest rejected). Status: held pending judge — merged/oversize 9978.5m2 footprint incl. later additions; historic core interpreted as whole mass.
Anchor = footprint ring vertex-mean (-97.0564797444, 47.9250853611), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 5.9m. Principal footprint frame -89.98 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.0: "9958m2 merged/oversize footprint incl. later additions (possible replacement) modelled as one historic mass." Stage-5 fix in `sculpt.py` `refine()`: classroom ribbon with piers, projecting glazed entrance/canopy and raised central parapet block (merged/oversize footprint identity unresolved, still flagged). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
