---
nrhp_ref: '100012055'
name: Byrne, Patrick E., House
state: north-dakota
county: Burleigh
city: Bismarck
address: 120 W. Ave. A
gers_id: 90d68458-9917-4f8c-9497-d4c3c3aab324
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Projecting bay/covered
  entry now read, but casement bands remain sparse and carved gable ornaments weak; substitute sources
  only.
lon: -100.7917805
lat: 46.80997
eave_height_m: 6.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012055
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Projecting bay/covered
    entry now read, but casement bands remain sparse and carved gable ornaments weak; substitute sources
    only.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.7917805
  lat: 46.80997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa43334fae3259c000016bd5ae674740fa43334fae3259c0babc395cab6747402c4a09c1aa3259c0babc395cab6747402c4a09c1aa3259c000016bd5ae674740fa43334fae3259c000016bd5ae674740
  bbox:
  - -100.791889
  - 46.809917
  - -100.791672
  - 46.810023
publishable: false
---

# 100012055 — Byrne, Patrick E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Prairie Style house 1912 Purcell/Feick/Elmslie, NOT digitized at NPS; substitute SAH Archipedia/SHPO: dark/red brick ground level, cream stucco upper, broadly overhanging gabled roof, large casement window bands, projecting upper bay over covered entry porch, wedge-shaped carved gable ornaments, brick chimney. Point-in-footprint score 90.

Chosen GERS `90d68458-9917-4f8c-9497-d4c3c3aab324` v2, score 90.0, dist 0.0m,
area 195.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: confident footprint; not digitized substitute; held.
Status: held pending judge. Held: NPS not digitized; substitute-source model held pending judge.
Anchor = footprint ring vertex-mean (-100.7917805, 46.80997), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.3m, total 8.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): projecting upper bay enlarged with casements over a post-supported covered entry, upper casement band densified, carved gable ornaments added; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
