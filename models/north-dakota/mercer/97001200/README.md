---
nrhp_ref: '97001200'
name: Beulah School
state: north-dakota
county: Mercer
city: Beulah
address: 205 2nd St., NW
gers_id: aa161ea6-f392-4049-8d42-5906f4fc520c
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Reddish brick, four-bay
  front and entrance hood improved, but merged 2247 m2 complex still swallows the 1920 school and additions
  read as blank blocks.
lon: -101.78044745925926
lat: 47.26510403333333
eave_height_m: 10.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001200
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Reddish brick,
    four-bay front and entrance hood improved, but merged 2247 m2 complex still swallows the 1920 school
    and additions read as blank blocks.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -101.78044745925926
  lat: 47.26510403333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000a17ebcfcf37159c0914d4dddf0a14740a17ebcfcf37159c026b73709efa14740dc65bfeef47159c026b73709efa14740dc65bfeef47159c09d2919a5f0a14740f2536694f87159c032e9efa5f0a14740f2536694f87159c0f01307d0efa14740cdcd37a2fb7159c0f01307d0efa14740972da3a2fb7159c05f6c109ce9a14740f2536694f87159c05f6c109ce9a14740f2536694f87159c0b20e4757e9a14740c6771849f17159c0b20e4757e9a14740c6771849f17159c0e3e0d231e7a1474093d5becaeb7159c0e3e0d231e7a14740c97553caeb7159c06379fc83eda14740885eebf7e97159c06379fc83eda14740befe7ff7e97159c0788f7ddaf2a14740c97553caeb7159c0788f7ddaf2a14740c97553caeb7159c054b99a86f2a14740fc17ad48f17159c054b99a86f2a14740c6771849f17159c026b73709efa14740d1eeeb1bf37159c026b73709efa14740078f801bf37159c0ccc12275f1a1474090ba42c4f27159c07e24dbaff1a147400602ae75f37159c01e728e95f3a1474012d841caf47159c066248cb0f2a14740d1306b18f47159c0c6d6d8caf0a14740a17ebcfcf37159c0914d4dddf0a14740
  bbox:
  - -101.7809836
  - 47.264868
  - -101.7799052
  - 47.2652461
publishable: false
---

# 97001200 — Beulah School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Beulah School (1920, additions 1930/1949/1953), 205 2nd St NW, Beulah. Section 7 + Photos 1-2 viewed: 2-story brick raised-basement Prairie School, original 47'5x74'6in rough reddish-brown brick, low-pitched hip roof wide eaves, south front 4 bays by brick pilasters, entrance bay 1 offset with concrete cap/hood + graduated steps, 3 windows/bay levels 2-3, single bay 4, concrete sill course, brick panels, later large additions east/west/north forming merged complex in footprint.
Match: point-in-footprint score 90 but 2247m2 merged school complex; 1920 school + additions modelled as massing within footprint, held merged/complex.
Chosen GERS `aa161ea6-f392-4049-8d42-5906f4fc520c` v2, score 90.0, 0.0m from
NRHP point, 2247.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-101.78044745925926, 47.26510403333333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 13.0m. Eave 10.5m/ridge 13m from photos (raised basement+2 stories); Overture height 6.45m complex mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

1920 school south front rebuilt as four pilaster-divided bays with three-window groups (bays 1-3, single bay 4) at levels 2-3, entrance hood on columns with graduated steps and concrete sill course; east/west additions given regular windows on their own faces and parapet bands; rough reddish-brown brick explicit. Merged-complex footprint trap remains as judged. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
