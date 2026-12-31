---
nrhp_ref: '95001488'
name: Plummer, Amos and Lillie, House
state: north-dakota
county: Traill
city: Hillsboro
address: 306 W. Caledonia Ave.
gers_id: 733d8518-ca51-492f-8616-3f3a394838ae
status: finished
held_reason: null
lon: -97.0663939
lat: 47.403199
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001488.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001488.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001488
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0663939
  lat: 47.403199
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b6cf74c03f4458c01aa88c7f9fb34740cd22145b414458c0af0b3f389fb347407fe48c17414458c0c2b0b26c9cb347408b78a16f414458c04b38995d9cb34740b5c93c4d414458c03a2f04ef9ab34740a93528f5404458c0b1a71dfe9ab34740c132dbba404458c0cadbb69498b347401bb226bb3e4458c0d56fcbec98b34740c2c5e5d33e4458c03aed84f299b3474034f790f03d4458c08d19f2199ab34740f27a30293e4458c015af0d709cb3474099ea138a3e4458c074b7465f9cb34740f23279b93e4458c0df7b6e579eb3474068bfffa03f4458c08b4f01309eb34740b6cf74c03f4458c01aa88c7f9fb34740
  bbox:
  - -97.0664939
  - 47.4030939
  - -97.0662805
  - 47.403305
publishable: true
---

# 95001488 — Plummer, Amos and Lillie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story rose-brick Queen Anne house, hip roof with gables each direction, dormer with carved pediment over triplet window, eyebrow window over 2nd-story balcony, south portico with round columns/initials pediment, wraparound veranda south+east, porte cochere east with Greek-portico gable, granite foundation. Photo viewed (south facade).

Chosen GERS `733d8518-ca51-492f-8616-3f3a394838ae` v2, score 90.0, dist 0.0m,
area 259.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.0663939, 47.403199), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.2m, total 10.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): wraparound veranda opened with columns/floor, porte-cochere portico gable, eyebrow window and balcony rail made legible; rose brick via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
