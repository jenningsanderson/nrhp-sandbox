---
nrhp_ref: '06000637'
name: Lundquist, Oliver and Gertrude, House
state: north-dakota
county: Burleigh
city: Bismarck
address: 622 W. Thayer St.
gers_id: 493565b1-acff-4e3a-8cf3-178a3c389625
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Assumptive nearest-footprint
  match unchanged; stucco/shingle split renders as a red patch (regression) and recessed porch is a canopy.
lon: -100.8001935
lat: 46.8079918
eave_height_m: 4.7
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000637.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000637.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000637
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Assumptive nearest-footprint
    match unchanged; stucco/shingle split renders as a red patch (regression) and recessed porch is a
    canopy.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.8001935
  lat: 46.8079918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003197546d373359c04dbc033c69674740a92f4b3b353359c07d40a03369674740f1f5b52e353359c015ab06616e6747407f4e417e363359c0e5266a696e674740670c7382363359c0c84109336d674740795dbf60373359c098bd6c3b6d6747403197546d373359c04dbc033c69674740
  bbox:
  - -100.800258
  - 46.807898
  - -100.800121
  - 46.808057
publishable: false
---

# 06000637 — Lundquist, Oliver and Gertrude, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Craftsman bungalow 1.5-story, stucco ground + front dormer, wood-shingle gable ends/rear dormer, side-facing gable, gabled dormers south+north, recessed entry porch SE corner under roof, exterior brick chimney west, attached garage north excluded from principal volume. Nomination photos interior only; exterior from Section 7.

Chosen GERS `493565b1-acff-4e3a-8cf3-178a3c389625` v2, score 33.1, dist 6.9m,
area 162.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 6.9m, score 33.1 (<34), flagged.
Status: held pending judge. Held: assumptive nearest-footprint match (6.9m, score 33.1); identity held.
Anchor = footprint ring vertex-mean (-100.8001935, 46.8079918), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.7m, total 7.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): recessed SE porch defined with floor/posts and the stucco-ground / shingle-upper material split made explicit; assumptive match unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
