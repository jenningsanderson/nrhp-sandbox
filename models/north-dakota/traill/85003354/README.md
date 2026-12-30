---
nrhp_ref: '85003354'
name: Grinager Mercantile Building
state: north-dakota
county: Traill
city: Mayville
address: 37 Main St. E
gers_id: 07f1a88b-b867-4a12-8323-e0ffcc7f85f1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; False-front gable
  enlarged and rose brick reads, but acanthus frieze/Roman arch/storefront remain shard-like.
lon: -97.325603
lat: 47.5001347
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003354
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; False-front gable
    enlarged and rose brick reads, but acanthus frieze/Roman arch/storefront remain shard-like.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.325603
  lat: 47.5001347
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000fe9364c2d45458c0ac9f484101c047400f10278bd65458c032c797f507c0474068244223d85458c0fc299f2f07c047406e88f19ad75458c057a9ea2f05c0474057a87f5ad65458c07702507b00c04740fe9364c2d45458c0ac9f484101c04740
  bbox:
  - -97.325692
  - 47.5000147
  - -97.3254858
  - 47.5002429
publishable: false
---

# 85003354 — Grinager Mercantile Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story rose-brick mercantile 1899, elaborate Victorian Gothic false-front gable (north) with sandstone acanthus frieze, bracketed cornice/coping, central brick Roman arch between sandstone-capped posts, dentil cornice, buff brick side walls, remodelled storefront. Photo viewed (from north, historic).

Chosen GERS `07f1a88b-b867-4a12-8323-e0ffcc7f85f1` v1, score 38.3, dist 1.7m,
area 188.2m2, sources ['OpenStreetMap']. Identity: confident: score 38.3, dist 1.7m.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.325603, 47.5001347), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.7m, total 7.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): Victorian Gothic false-front gable enlarged with acanthus frieze, Roman arch and capped posts; storefronts restored; rose brick via wall baseColorFactor; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
