---
nrhp_ref: '92000900'
name: Lincoln, John J., House
state: west-virginia
county: mcdowell
city: Elkhorn
address: N of US 52
gers_id: db839708-01f8-48e1-b4d7-d67096085e4e
overture_version: 1
status: finished
held_reason: null
lon: -81.4123948375
lat: 37.3853462
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000900
anchor:
  lon: -81.4123948375
  lat: 37.3853462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000098442a9625a54c045f5d6c056b14240e9167085665a54c0ce6850d955b1424049f19650665a54c0c9833ea253b14240c0554387655a54c0ed2b0fd253b14240fcccb458655a54c06b2519de51b14240afeded96645a54c0654e3c0c52b14240d9278062645a54c08ae8d7d64fb14240986fd811625a54c00c23186250b14240098442a9625a54c045f5d6c056b14240
  bbox:
  - -81.4125074
  - 37.385249
  - -81.4122357
  - 37.38546
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000900 — Lincoln, John J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): Four distinct half-timbered gables modelled (front grid, west-main verticals over the wood-shingled gable, west-rear verticals, east-extension diamond); hipped wrap-around porch across the facade and part of the east side with flat-arched spans, columns and balustrade; west segmental bay, three-part multipaned foundation window with stone voussoirs, glass-enclosed rear east room, narrow rear elevator shaft and second-story rear sleeping porch over the rear entrance added; coursed rough stone foundation and broad craftsman stone chimney distinguished. Contributing rear I-house still excluded. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

1899 coal operator house, roughly L plan, coursed rough stone foundation, clapboard walls (wood shingles one west gable), original copper roof, intersecting multigabled roofline with four distinct half-timbered gables, center north entrance behind hipped wrap-around porch across facade and part east side with flat-arched spans and balustrade, two-story east gabled extension, glass-enclosed rear east room, narrow rear elevator shaft, second-story rear sleeping porch, west segmental bay, craftsman stone fireplace/chimney. Section 7 + Photos viewed (pale clapboard, steep intersecting gables, porch). Contributing rear I-house not modelled.


## Match decision

Top candidate score 36.7, dist 3.3 m, 365.6 m2 oversize incl. porch/extensions. Accepted, flagged partial/merged.
Anchor = footprint ring vertex-mean (-81.4123948375, 37.3853462),
never the NRHP point [-81.41246489099996, 37.38530657200005]. Footprint 365.6 m2,
dist 3.3 m, score 36.7, sources ['OpenStreetMap'],
name None. Footprint problem: partial/merged: porch/extensions in footprint; rear I-house excluded.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.8 m. Eave 7.0 m / total 10.8 m from two stories + steep gables photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000900 Lincoln, John J., House

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1899 coal operator house, roughly L plan, coursed rough stone foundation, clapboard walls with wood shingles on one west gable, original copper roof, intersecting multigabled roofline with four distinct half-timbered gables, center north entrance behind hipped wrap-around porch across facade and part east side with flat-arched spans and balustrade, two-story east gabled extension, glass-enclosed rear east room, narrow rear elevator shaft, second-story rear sleeping porch, west segmental bay and foundation window, craftsman stone fireplace/chimney; contributing rear I-house excluded); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | Intersecting gables, east extension and rear wing present, but porch is a shed roof not the documented hipped wrap-around porch, and glass rear room, elevator shaft and sleeping porch are absent. |
| Openings/bays | 2.5 | Generic two/three-bay sash and centre door only; west segmental bay, foundation three-part window and documented bay pattern absent. |
| Features | 2.5 | Half-timber token strips on one gable only of four distinct designs, porch columns/rail present without flat-arched spans, chimney plain. |
| Materials/color | 3.5 | Pale clapboard with green copper roof is plausible; stone foundation and shingled west gable not distinguished. |
| Footprint fit | 3.0 | Score 36.7 at 3.3 m, 365.6 m2 oversize including porch/extensions; contributing rear I-house correctly excluded. |

Final scores: 3.0/2.5/2.5/3.5/3.0 = 2.90
Verdict: HELD
Largest discrepancy: Four distinct half-timbered gables and the hipped wrap-around porch with flat-arched spans — the house's outstanding characteristics — are token/absent.
footprintProblem: too-big

Specific fix instructions:
- Model half-timber designs in all four gables, hipped wrap-around porch with flat-arched spans and balustrade, and the shingled west gable.
- Add west segmental bay, foundation window, glass-enclosed rear room, elevator shaft and rear sleeping porch, or flag each omission.
- Distinguish coursed stone foundation and craftsman stone chimney.
- Regression/detail pass: sash rhythm regular, multigable silhouette correct, no spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Intersecting multigables, east extension, hipped wrap-around porch, glass rear room, elevator shaft and sleeping porch now present. |
| Openings/bays | 3.5 | Centre entrance, west segmental bay and three-part foundation window added to sash rhythm. |
| Features | 3.5 | Four distinct half-timbered gables, flat-arched porch spans/balustrade and craftsman stone chimney modelled. |
| Materials/color | 3.5 | Pale clapboard, green copper roof, shingled west gable and coursed stone foundation distinguished. |
| Footprint fit | 3.0 | 365.6 m2 oversize including porch/extensions at 3.3 m; contributing rear I-house correctly excluded. |

Final scores: 4.0/3.5/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Oversize footprint and half-timber detail remains coarse at render scale.
footprintProblem: too-big

Specific fix instructions:
- No required fix for pass; optional refinement of largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
