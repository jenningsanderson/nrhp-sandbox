---
nrhp_ref: '77001031'
name: Eielson, Carl Ben, House
state: north-dakota
county: Traill
city: Hatton
address: 405 8th St.
gers_id: 06c26d12-53e4-4d51-be08-b6ccdfe2a9cd
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; White frame and
  Palladian gables/finials now read, but openings remain sparse and porch/turret detail is weak.
lon: -97.4558954
lat: 47.6378194
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001031.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001031.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001031
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; White frame and
    Palladian gables/finials now read, but openings remain sparse and porch/turret detail is weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.4558954
  lat: 47.6378194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000003d87e8c62a5d58c0ad7598e5a1d147401f82aad12b5d58c011d9ac9fa3d14740eab303ae2b5d58c065051ac7a3d147406c335f6f2c5d58c011a56208a5d14740a20106932c5d58c0be78f5e0a4d14740780c8ffd2c5d58c0d5a01e91a5d147406cbd95db2c5d58c08d36d8e5a5d14740fb8e86f82c5d58c040f5b468a6d1474030a248522d5d58c0995423aaa6d14740a17197b32d5d58c04628b682a6d147405ad93ee42d5d58c02224c10aa6d14740cb074ec72d5d58c0dba50d87a5d14740f541e0922d5d58c01d397760a5d1474042dc8b1e2e5d58c04c05cbc7a4d147404799c3a42e5d58c082bc68d9a4d147404135142d2f5d58c005871744a4d1474023ee563b2f5d58c006a1bc8fa3d14740535e865a2e5d58c04e9b711aa2d1474053a3a1902e5d58c09b38b9dfa1d14740a78d8fbb2d5d58c0d828907ea0d14740a74874852d5d58c08a8b48b9a0d14740a25d2adb2c5d58c09c58969e9fd147403d87e8c62a5d58c0ad7598e5a1d14740
  bbox:
  - -97.4560078
  - 47.6376837
  - -97.4557359
  - 47.6378987
publishable: false
---

# 77001031 — Eielson, Carl Ben, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

White frame 2.5-story house ~50x70ft, hipped roof interrupted by gables with Palladian windows/finials, polygonal turret atop west corner of front porch with flaring domed roof, Doric-column porch with circular north end/conical roof, shingled string course, large chimney. Photos viewed (facade+SW).

Chosen GERS `06c26d12-53e4-4d51-be08-b6ccdfe2a9cd` v2, score 90.0, dist 0.0m,
area 245.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident: point-in-footprint, score 90.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.4558954, 47.6378194), never the NRHP point.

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

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): two gables with Palladian arched windows and finials now interrupt the hip roof; white frame colour reads via the wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
