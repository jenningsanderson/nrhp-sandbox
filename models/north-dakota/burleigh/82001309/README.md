---
nrhp_ref: '82001309'
name: Bismarck Tribune Building
state: north-dakota
county: Burleigh
city: Bismarck
address: 22 N. 4th St.
gers_id: 7e8d7d96-ab9f-4bd6-a6cf-6c162c352a6b
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Merged-block low
  slab unchanged; deep-red brick reads but pilaster bays cover only part of fronts, diamond/fretwork weak.
lon: -100.786586
lat: 46.8070088
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001309
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Merged-block low
    slab unchanged; deep-red brick reads but pilaster bays cover only part of fronts, diamond/fretwork
    weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.786586
  lat: 46.8070088
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004d4eed0c533259c05d177e703e67474041bad8b4523259c0d2191879596747409b70afcc5b3259c0b4006dab59674740a704c4245c3259c0107a36ab3e6747404d4eed0c533259c05d177e703e674740
  bbox:
  - -100.786874
  - 46.806593
  - -100.786298
  - 46.807424
publishable: false
---

# 82001309 — Bismarck Tribune Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Tribune Building 1920 Prairie School: 2 stories, 50ft Fourth (east) x 140ft Thayer (north), deep-red Hebron brick + cream terra-cotta, pilasters 3 bays east/7 north, fretwork stringcourse + parapet coping, diamond terra-cotta panels, rounded-arch centre east parapet, decorated entries + First Printers relief. Photo viewed (from southeast). Footprint 3883m2 merged block; north-strip portion modelled.

Chosen GERS `7e8d7d96-ab9f-4bd6-a6cf-6c162c352a6b` v2, score 90.0, dist 0.0m,
area 3882.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: merged block footprint; portion modelled, held.
Status: held pending judge. Held: merged footprint 3883m2 vs ~650m2 building; north portion modelled, identity held.
Anchor = footprint ring vertex-mean (-100.786586, 46.8070088), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.2m, total 9.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): merged-block silhouette: pilasters across all 7 north / 3 east bays, diamond terra-cotta discs, fretwork stringcourse and rounded-arch parapet; deep-red brick via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
