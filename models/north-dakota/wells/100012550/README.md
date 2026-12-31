---
nrhp_ref: '100012550'
name: Harvey High School
state: north-dakota
county: Wells
city: Harvey
address: 811 Burke Avenue
gers_id: a8746010-a07a-4f7f-9709-430f370b2a9e
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Principal block
  now distinguished but Art Moderne central entrance is rear/weak in render and additions blank; NPS not
  digitized, volume inferred in merged complex.
lon: -99.93198114444445
lat: 47.76891186666667
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012550.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012550.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012550
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Principal block
    now distinguished but Art Moderne central entrance is rear/weak in render and additions blank; NPS
    not digitized, volume inferred in merged complex.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.93198114444445
  lat: 47.76891186666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003fc4060ba7fb58c02b0f779a71e2474062156f649efb58c01184752d6be247407abc35559cfb58c002c4133070e24740ecdcb419a7fb58c02e86bc2f78e24740512c5cfba7fb58c05e58480a76e247409e98f562a8fb58c046729e5676e2474061d394aeaafb58c0973b33c170e24740f0be2a17aafb58c0aff3ca5070e24740e84b6f7faefb58c0614d0a9865e24740fa9c1617a2fb58c083e629615ce2474072d64c63a0fb58c063d57b8560e24740bff79221a2fb58c00970d5d061e24740ae08a3fe9ffb58c0b3171b0467e247402283818ca5fb58c0ab483b246be247400aaea877a7fb58c031ddda7866e2474074023f4fa8fb58c03ccd131967e24740f95ff8d2a5fb58c07b489d256de247404b557f29a8fb58c09eea35e26ee247403fc4060ba7fb58c02b0f779a71e24740
  bbox:
  - -99.9325255
  - 47.7684442
  - -99.9314168
  - 47.7692928
publishable: false
---

# 100012550 — Harvey High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Former Harvey High School now B.M. Hanson Elementary, built three stages incl. 1939 PWA restrained Art Moderne addition, two-story tan brick symmetrical rows of rectangular windows, central entrance (SHPO/search substitute; NPS Text/Photos not digitized). Merged complex footprint; principal block only.

Chosen GERS `a8746010-a07a-4f7f-9709-430f370b2a9e` v1, score 90.0, dist 0.0m,
area 3457.7m2, sources ['OpenStreetMap']. Identity: certain identity point-in merged footprint score 90 3458m2; volume inference, held.
Status: held pending judge. Held: NPS not digitized; merged school complex footprint, principal block modelled, held.
Anchor = footprint ring vertex-mean (-99.93198114444445, 47.76891186666667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.8m, total 9.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Principal two-story block shrunk/distinguished from lower set-back additions within the merged complex footprint; symmetrical dark window rows on all elevations, string courses, and a stepped Art Moderne central entrance with piers, vertical window strip and name panel (NPS not digitized, substitute evidence). Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
