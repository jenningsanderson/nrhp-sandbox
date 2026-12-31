---
nrhp_ref: 08000735
name: Dickinson (Carnegie Area) Public Library
state: north-dakota
county: Stark
city: Dickinson
address: 139 3rd St. W.
gers_id: 5572852a-2b6d-4c8c-b1e2-acf21220d4eb
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Pediment/Doric entrance,
  dark basement and subordinated addition improved, but fragmented ML footprint (largest piece only) fails
  fit and addition still dominates.
lon: -102.78819795714286
lat: 46.883869985714284
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000735.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000735.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000735
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Pediment/Doric
    entrance, dark basement and subordinated addition improved, but fragmented ML footprint (largest piece
    only) fails fit and addition still dominates.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.78819795714286
  lat: 46.883869985714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000096911f9672b259c0a154b1e721714740f5b0619772b259c0a72b8eb921714740560dc2dc6eb259c07246de832171474044b9d9c46eb259c058f89fa124714740c5854dae73b259c0c394ede824714740421a5fc573b259c0424c78f82171474096911f9672b259c0a154b1e721714740
  bbox:
  - -102.7883161
  - 46.8838353
  - -102.7880108
  - 46.8839389
publishable: false
---

# 08000735 — Dickinson (Carnegie Area) Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Dickinson Carnegie Public Library (1908, WPA west addition), 139 3rd St W. Section 7 read (Photos not digitized): 48x36ft raised 1-story white mottled brick, Bedford stone trim, north front stone pillars cornice+pediment, Doric entrance massive stone pillars, 'Public Library 1908' inscription, oak/beveled glass doors diamond-pane sidelights/transom, dark brick basement separated molded stone course, 6 wide + 6 high windows, hipped roof; 2-story west addition light brick molded concrete trim, west grade entrance.
Match: assumptive+fragmented: ML footprints fragment library+addition; largest 239m2 piece chosen 12.7m score 27.3, held.
Chosen GERS `5572852a-2b6d-4c8c-b1e2-acf21220d4eb` v4, score 27.3, 12.7m from
NRHP point, 239.1m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.78819795714286, 46.883869985714284), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 9.4m. Eave 6.8m/ridge 9.4m raised 1-story + basement.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

North entrance given a true triangular pediment on entablature with four Doric stone pillars, inscription panel and wider steps; dark brick basement with molded stone course explicit; west WPA addition subordinated (lower, narrower, regular windows on all faces). Fragmented-footprint trap remains as judged. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
