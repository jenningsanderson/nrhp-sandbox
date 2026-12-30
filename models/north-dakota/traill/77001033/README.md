---
nrhp_ref: '77001033'
name: Great Northern Railway Depot
state: north-dakota
county: Traill
city: Mayville
address: Front St.
gers_id: 4d972ea6-5626-4ad2-86f8-a8ac70c81d65
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick and segmental-arch
  openings densified, but platform-merged footprint is wider than 28ft depot and freight doors/bay weak.
lon: -97.3239815
lat: 47.4999779
eave_height_m: 3.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001033
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick and segmental-arch
    openings densified, but platform-merged footprint is wider than 28ft depot and freight doors/bay weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.3239815
  lat: 47.4999779
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000aa9a20eabe5458c011db824a01c04740b18e3e41bd5458c017f4de1802c0474028bfa0e0bd5458c0a0956a5501c04740699725f0bd5458c024f0879fffbf474076a49f15bd5458c0b911bb5bfebf4740c3fccba4bc5458c07e552e54febf47402ef8d96dbc5458c0783cd285fdbf4740886e51c1bc5458c08aef7a1ffdbf4740c946d6d0bc5458c00e4a9869fbbf4740a0b3bbf6bb5458c00facf424fabf47406b7583b2ba5458c01bb6d210fabf4740246d99c2b95458c02c634337fbbf4740adf47fb3b95458c0a80826edfcbf4740d6879a8dba5458c013e7f230febf47403b3602f1ba5458c0b9e3a837febf474023394f2bbb5458c00cf67013ffbf4740c4bde8e1ba5458c04209336dffbf474083e563d2ba5458c0beae152301c04740ac787eacbb5458c0bd4cb96702c047404c6da983bc5458c00b46257502c04740acd73e2ebb5458c028733d1b03c04740dcfc1aa4bb5458c0219628d604c04740dabffc5fbf5458c00afe6d0503c04740aa9a20eabe5458c011db824a01c04740
  bbox:
  - -97.3241806
  - 47.4998189
  - -97.3238343
  - 47.5001476
publishable: false
---

# 77001033 — Great Northern Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story brick depot 28x137ft, stone foundation, steep wood-shingled hipped roof over main north block, gabled freight wing south, segmental-arch openings, 9/9 sash, rectangular window bay + entrances east (track) side, freight doors S/E/W of wing, two brick chimneys. Photo viewed (facade east+south). Footprint wider than building (platform/merged); modelled narrow long volume centred in footprint.

Chosen GERS `4d972ea6-5626-4ad2-86f8-a8ac70c81d65` v1, score 34.7, dist 5.3m,
area 450.0m2, sources ['OpenStreetMap']. Identity: confident: score 34.7, dist 5.3m; footprint oversize flagged.
Status: held pending judge. Held: footprint oversize vs 28ft width; narrow volume centred, identity held pending judge.
Anchor = footprint ring vertex-mean (-97.3239815, 47.4999779), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.8m, total 6.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): segmental-arch openings densified both sides, freight doors and track-side bay enlarged; brick via wall baseColorFactor, platform-merged footprint trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
