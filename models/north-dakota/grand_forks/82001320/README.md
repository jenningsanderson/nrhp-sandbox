---
nrhp_ref: '82001320'
name: Dakota Block
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 21 S. 4th St.
gers_id: 16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 2-bay storefront/awning
  front now reads; upper X sash and plain side elevations cap quality.
lon: -97.0301702
lat: 47.9239034
eave_height_m: 10.5
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001320
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; 2-bay storefront/awning
    front now reads; upper X sash and plain side elevations cap quality.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0301702
  lat: 47.9239034
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000baf770c9f14158c0480a760d44f647409ff3098fec4158c04b7e7a223ef6474070308ad4ea4158c0145f48e240f647408b34f10ef04158c0e86b96cb46f64740baf770c9f14158c0480a760d44f64740
  bbox:
  - -97.0303825
  - 47.9237712
  - -97.0299579
  - 47.9240355
publishable: false
---

# 82001320 — Dakota Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Dakota Block (1896): 3-story flat-roofed brick commercial, rectangular long plan, commercial vernacular; text + photos viewed.

Chosen GERS `16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd` v2, area 380.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint, score 90, 380.3m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0301702000, 47.9239034000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 11.3m. Principal footprint frame -39.83 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "2-bay front, storefront and awning in photo absent; windows placed on side, front blank." Stage-5 fix in `sculpt.py` `refine()`: 2-bay storefront front with awning/sign band and regular upper sash on both short ends, cornice, and larger S side sash. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
