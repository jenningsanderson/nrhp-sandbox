---
nrhp_ref: '78001995'
name: First State Bank of Buxton
state: north-dakota
county: Traill
city: Buxton
address: 423 Broadway St.
gers_id: 27b878da-f068-4caa-9ea7-c637fb2bf1ea
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Merged 671m2 footprint
  portion unchanged; 3-bay granite facade/cornice/BANK lunette render only as corner shards, walls grey.
lon: -97.0981009
lat: 47.6026798
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001995.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001995.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001995
quality:
  verdict: HELD
  score: 2.6
  footprint_fit: 2
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted; Merged 671m2 footprint
    portion unchanged; 3-bay granite facade/cornice/BANK lunette render only as corner shards, walls grey.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -97.0981009
  lat: 47.6026798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ed0e2906484658c0359886e123cd474040c868d3474658c08ae4d0c721cd4740c6a4bf97424658c04232d3ac22cd4740fbfc9c27434658c0093543aa28cd47404534153d4b4658c045251a4927cd4740f2c28cdf4a4658c09516896423cd4740ed0e2906484658c0359886e123cd4740
  bbox:
  - -97.0983422
  - 47.6025934
  - -97.0978145
  - 47.6028035
publishable: false
---

# 78001995 — First State Bank of Buxton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story granite bank 26x46ft, flat roof, 3-bay east facade, corbeled granite cornice, round arches over door + two windows, stained-glass BANK lunette, glass-block infill, four small north windows, blank south/rear, tall brick chimney rear. Photo viewed (facade E + N). Footprint 671m2 is merged block; modelled bank-sized portion at east edge.

Chosen GERS `27b878da-f068-4caa-9ea7-c637fb2bf1ea` v2, score 38.2, dist 1.8m,
area 671.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: merged/oversize footprint; portion modelled, held.
Status: held pending judge. Held: merged footprint 671m2 vs 111m2 bank; east portion modelled, identity held.
Anchor = footprint ring vertex-mean (-97.0981009, 47.6026798), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.3m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): three-bay granite facade piers, enlarged central arch, BANK lunette disc and corbelled cornice made legible; merged-footprint portion trap unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
