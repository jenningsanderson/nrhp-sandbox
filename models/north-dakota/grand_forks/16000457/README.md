---
nrhp_ref: '16000457'
name: St. Michael's Parochial School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 504 5th Ave., N.
gers_id: eb7a6509-aee2-453d-8fba-cd1727118212
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Round-arch sash/entry/cupola
  added but 3-building complex still one flat-roof slab; hipped roof/dormers not restored (dormers read
  as chimneys).
lon: -97.0396992621
lat: 47.9267776414
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000457.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000457.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000457
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Round-arch sash/entry/cupola
    added but 3-building complex still one flat-roof slab; hipped roof/dormers not restored (dormers read
    as chimneys).
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.0396992621
  lat: 47.9267776414
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000d351691f864258c0a44f502f9df64740a4e77173854258c02dd736209df6474086ba59cd844258c08578245e9ef64740d81f7244884258c0d798219fa1f6474061c1fd80874258c0245e4315a3f64740136635b8884258c076cc2f39a4f64740c66cc9aa884258c0ed86c844a5f647400da3c5be894258c0fe052747a6f647400cb732978a4258c0ca54c1a8a4f647401e1f88878b4258c02ea4688aa5f647404dff48c78b4258c040e14790a5f647402fe301c08c4258c0e0ec7b79a6f64740be3e29498d4258c099261186a6f64740462234828d4258c06f1d2d18a6f647401cfc0e8f8e4258c04cd18030a6f6474081d888168f4258c0a6924b2da5f64740e62acc318f4258c02a63320ba3f6474034805c878f4258c0651fbf12a3f647406f394d55904258c024647b88a1f647407c1b51908e4258c061f82ddf9ff647400b630b418e4258c09c6c0377a0f64740738577b9884258c0b10342469bf64740798a66af884258c01c446b459bf6474037e0f3c3884258c03a9160aa99f64740d21a834e884258c011887c3c99f64740c7fc378a874258c0dbd0de2a99f64740e45afe8d874258c0e179a9d898f64740850daa68874258c04c16f71f99f64740d3d80352874258c04034f3e49af64740d351691f864258c0a44f502f9df64740
  bbox:
  - -97.0400594
  - 47.9265395
  - -97.0393556
  - 47.9269569
publishable: false
---

# 16000457 — St. Michael's Parochial School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

St. Michael's Parochial School complex: 1916 Romanesque/Colonial Revival brick school (2 stories + raised basement + attic, hipped shingle roof, hipped dormers, Colonial cupola with cross, round-arch entry) attached to 1949 Youth Center and 1953 modernist addition, all brick; Section 7 read, Photos placeholder.

Chosen GERS `eb7a6509-aee2-453d-8fba-cd1727118212` v4, area 1097.2m2, sources ['Microsoft ML Buildings'].
Identity: held: 1097.2m2 complex footprint at 35.3m, only school-scale candidate. Status: held pending judge — assumptive 35.3m and 3-building complex in one footprint.
Anchor = footprint ring vertex-mean (-97.0396992621, 47.9267776414), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 11.0m. Principal footprint frame -34.67 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.3: "1916 hipped roof, dormers, Colonial cupola with cross and round-arch entry absent; 3-building complex as one flat slab." Stage-5 fix in `sculpt.py` `refine()`: regular tall round-arch S sash, large round-arch entry with steps, wing-joint pilasters, three hipped dormers and enlarged Colonial cupola with cross. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
