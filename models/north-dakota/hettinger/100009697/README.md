---
nrhp_ref: '100009697'
name: Erickson, Andrew, Barn
state: north-dakota
county: Hettinger
city: Hettinger
address: "1104 7\u1D57\u02B0 St NE"
gers_id: 82043096-8313-43bd-bead-0786ca7d6ab8
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Red cedar/grey sidewall
  and Gothic arch improved and inferred vents removed, but nomination not digitized and identity assumptive
  by dimensions only, so openings/features/footprint cannot pass.
lon: -102.51494619999998
lat: 46.152623
eave_height_m: 2.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009697
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Red cedar/grey
    sidewall and Gothic arch improved and inferred vents removed, but nomination not digitized and identity
    assumptive by dimensions only, so openings/features/footprint cannot pass.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.51494619999998
  lat: 46.152623
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000438bd8bf7a059c0f52f49658a1347400438bd8bf7a059c0a33d5e4887134740e44ba8e0f0a059c0a33d5e4887134740e44ba8e0f0a059c0f52f49658a1347400438bd8bf7a059c0f52f49658a134740
  bbox:
  - -102.515109
  - 46.152566
  - -102.514702
  - 46.152661
publishable: false
---

# 100009697 — Erickson, Andrew, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Andrew Erickson Barn (1952), 1104 7th St NE, Hettinger. Nomination Text+Photos NOT digitized (placeholder); substitute evidence SHSND release: common dairy/beef barn, low concrete sidewall, Gothic-arched roof, 30x100ft, cedar siding painted (red in press photo description), original windows. Modelled from those stated facts only; openings inferred rhythm, flagged.
Match: assumptive by dimensions: nomination not digitized; 31.1x10.5m footprint 151m from point matches reported 30x100ft Gothic-arch barn, nearest candidates rejected as too small/square; held.
Chosen GERS `82043096-8313-43bd-bead-0786ca7d6ab8` v4, score 0.0, 151.2m from
NRHP point, 332.3m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.51494619999998, 46.152623), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 2.2m, total 8.2m. Concrete sidewall 2.2m/arch top 8.2m estimated for 30ft-wide Gothic barn; no nomination heights digitized.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Red cedar siding made explicit over a grey low concrete sidewall; Gothic-arched roof smoothed to seven segments per side with arch-following gable infill and ridge cap; inferred roof vents removed. Nomination not digitized and assumptive-by-dimensions identity remain as judged; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
