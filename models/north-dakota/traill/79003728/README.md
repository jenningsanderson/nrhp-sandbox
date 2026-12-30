---
nrhp_ref: '79003728'
name: Stomner House
state: north-dakota
county: Traill
city: Mayville
address: 32 3rd St., NE
gers_id: 5e41ab24-8f9f-4281-92be-39473267a288
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Sunburst/porch posts
  now read, but assumptive match unchanged and round-arch shingled bay/screened porch remain weak.
lon: -97.3228631
lat: 47.5018488
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003728.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003728.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003728
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Sunburst/porch
    posts now read, but assumptive match unchanged and round-arch shingled bay/screened porch remain weak.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -97.3228631
  lat: 47.5018488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000009c21550a85458c02d93e1783ec04740928b7b3da95458c0870cf5053ec047405c02f04fa95458c0336abe4a3ec04740a321e351aa5458c093e8c0cd3dc04740d9aa6e3faa5458c0e68af7883dc047401fca6141ab5458c0b149230b3dc047404fdbd0deaa5458c04d4233993bc047404f96b5a8aa5458c0537534b33bc047404a35a26aaa5458c01daa29c93ac047405c751daaa95458c0a6bb46263bc047404a213592a95458c071a884cc3ac0474057be1d97a75458c0caed4dc23bc0474009c21550a85458c02d93e1783ec04740
  bbox:
  - -97.3229526
  - 47.501794
  - -97.3227289
  - 47.5019065
publishable: false
---

# 79003728 — Stomner House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

2.5-story wood-frame hip-roofed house, full-height gabled facade projection west with round-arch shingled bay, paired windows, sunburst tympanum, 1-story screened porch across facade + north side with turned posts, 2.5-story gabled bay north, stained-glass stair windows south. Photo viewed (facade gable from west).

Chosen GERS `5e41ab24-8f9f-4281-92be-39473267a288` v2, score 29.6, dist 10.4m,
area 136.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 10.4m, score 29.6 (<34), flagged.
Status: held pending judge. Held: assumptive nearest-footprint match (10.4m, score 29.6); identity held.
Anchor = footprint ring vertex-mean (-97.3228631, 47.5018488), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): round-arch shingled facade bay, sunburst tympanum disc and screened-porch posts/floor made legible; assumptive match unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
