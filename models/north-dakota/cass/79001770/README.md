---
nrhp_ref: '79001770'
name: Grand Lodge of North Dakota, Ancient Order of United Workmen
state: north-dakota
county: Cass
city: Fargo
address: 112-114 N. Roberts St.
gers_id: 698be398-414d-459c-90b1-037f42e02b13
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick, quoins, bracketed
  cornice improved; insignia/sign on far front weak and assumptive larger/merged footprint.
lon: -96.79009162
lat: 46.87748262
eave_height_m: 11.3
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001770
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Brick, quoins,
    bracketed cornice improved; insignia/sign on far front weak and assumptive larger/merged footprint.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -96.79009162
  lat: 46.87748262
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000059bed3098d3258c0ee31474552704740ad1397e3953258c064b895b954704740adcbdf73963258c065deaaeb5070474023d6879a8d3258c0f0575c774e704740237a63528d3258c0b924bd5e5070474059bed3098d3258c0ee31474552704740
  bbox:
  - -96.7904329
  - 46.8773946
  - -96.7898583
  - 46.8775856
publishable: false
---

# 79001770 — Grand Lodge of North Dakota, Ancient Order of United Workmen

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

A.O.U.W. Grand Lodge: 3-story medium-brown iron-spot brick, stone quoins/frames, paired arched 2nd/3rd windows in 2-1-2 rhythm, bracketed cornice wrapping corners, brick/stone parapet with insignia, later Interstate Business College sign; photo viewed.

Chosen GERS `698be398-414d-459c-90b1-037f42e02b13` v2, area 553.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: held: assumptive nearest footprint 16.0m, score 24 (below 34), footprint larger/merged eastward. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.79009162, 46.87748262), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.3m, total 12.6m. Front face: W.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.7: "Bracketed cornice, stone quoins, parapet insignia and college sign weak/absent." Stage-5 fix in `sculpt.py` `refine()`: alternating stone quoins, bracketed wrapping cornice, parapet insignia disc, and college sign board with letter blocks on the W front. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
