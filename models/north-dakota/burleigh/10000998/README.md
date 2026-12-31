---
nrhp_ref: '10000998'
name: Depression Era Work Relief Construction Features at Menoken State Historic Site
state: north-dakota
county: Burleigh
city: Bismarck
address: 171st St and 32nd Ave NE; 1.7 mi N of Menoken
gers_id: c91ebb69-6329-4c32-988c-0bd143ad1f9e
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Footprint reassigned
  146m and photos not digitized; cobble courses render as detached brown blocks (regression vs plain piers).
lon: -100.5208732
lat: 46.8408613
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000998
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Footprint reassigned
    146m and photos not digitized; cobble courses render as detached brown blocks (regression vs plain
    piers).
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.5208732
  lat: 46.8408613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e609df56552159c08a8b48b9a06b4740222290a6552159c042bfa552a26b47405704a4a2562159c0e32c36f7a16b47401becf252562159c02bf9d85da06b4740e609df56552159c08a8b48b9a06b4740
  bbox:
  - -100.5209128
  - 46.8408315
  - -100.5208337
  - 46.8408912
publishable: false
---

# 10000998 — Depression Era Work Relief Construction Features at Menoken State Historic Site

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

WPA interpretive kiosk: granite cobblestone corner piers + waist-high (42in) half walls with view ports, uncased west entry with log lintel, overscaled log framing, gabled cedar-shake roof, radiused NE porch, flagstone floor; gateway walls excluded. Photos not digitized (text only). Nearest ML footprint 8x8m at 146m from GIS point reassigned as kiosk.

Chosen GERS `c91ebb69-6329-4c32-988c-0bd143ad1f9e` v4, score 0.0, dist 142.4m,
area 26.6m2, sources ['Microsoft ML Buildings']. Identity: reassigned nearest small footprint 146m; text-only; held.
Status: held pending judge. Held: reassigned footprint 146m from GIS point, photos not digitized; identity held.
Anchor = footprint ring vertex-mean (-100.5208732, 46.8408613), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.4m, total 5.0m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): granite cobble pier courses, overscaled log framing posts and half-wall cap made legible; reassigned footprint / not-digitized photos unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
