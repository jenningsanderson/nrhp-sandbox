---
nrhp_ref: '77001035'
name: Robinson, Col. William H., House
state: north-dakota
county: Traill
city: Mayville
address: 127 4th Ave., NE
gers_id: c4b5ab49-7840-4d64-9042-2db3ad786f35
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stair tower enlarged,
  chimney rooted and white walls read; sash rhythm still sparse/X-shard and Ionic porch weak.
lon: -97.3225847
lat: 47.5029122
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001035
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stair tower enlarged,
    chimney rooted and white walls read; sash rhythm still sparse/X-shard and Ionic porch weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.3225847
  lat: 47.5029122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002df7b825a85458c0abe39de85fc04740ec4fe273a75458c04d710b4c5dc0474063e2a0cea65458c01e49939c5dc047405160a692a65458c04eb9c2bb5cc04740946f1173a45458c0dcb529c35dc04740d6479682a45458c0fa580bfd5dc0474053b131afa35458c0e8a562635ec047401d56b8e5a35458c02f803a2f5fc047409a01d30ea45458c03b8a181b5fc04740f3774a62a45458c0ab6dd45460c04740e7285140a45458c08d823bab60c04740ed5b525aa45458c04b79083e61c0474023861dc6a45458c0c852358b61c0474005b28d2ea55458c0282d5c5661c04740828bba7ba55458c0b1cee79260c04740ab387aa1a55458c08707832161c047402df7b825a85458c0abe39de85fc04740
  bbox:
  - -97.3227629
  - 47.50283
  - -97.3224905
  - 47.5029768
publishable: false
---

# 77001035 — Robinson, Col. William H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story wood-frame house ~38x52ft, hip-roofed rectangular volume, octagonal tower NE corner, 1-story Ionic porch SE, lower 2-story gabled extension, semicircular stair tower south, brick chimney. Photo viewed (facade east+north).

Chosen GERS `c4b5ab49-7840-4d64-9042-2db3ad786f35` v2, score 36.6, dist 3.4m,
area 201.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: score 36.6, dist 3.4m.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.3225847, 47.5029122), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): semicircular stair tower enlarged, regular two-storey sash rhythm restored on the east front, chimney rooted into the roof; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
