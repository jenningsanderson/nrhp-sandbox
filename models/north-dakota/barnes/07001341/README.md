---
nrhp_ref: '07001341'
name: Valley City Municipal Auditorium
state: north-dakota
county: Barnes
city: Valley City
address: 320 Central Ave. S.
gers_id: 46bab521-a603-491d-b6a3-62a519846730
status: finished
held_reason: null
lon: -98.00358571000001
lat: 46.920862795
eave_height_m: 9.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001341
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.00358571000001
  lat: 46.920862795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000097d8c6e9358058c09fd623c3e075474020d3da34368058c0e0979fc0e075474026efd23c368058c07a562d44e27547405b441493378058c02d5dc136e27547400d62b197378058c0152f6013e3754740873a072a3e8058c0e54e9fd3e2754740d41c6a253e8058c0923cd7f7e1754740c8821d5a3f8058c06fc218ece1754740218667533f8058c0c322d0aae07547403f29498d3f8058c004e44ba8e0754740b67350783f8058c000a94d9cdc75474098d06e3e3f8058c02a28fb9ddc75474086938f383f8058c02ab8697ddb7547405d8d47043e8058c04e322889db75474016b0d3fe3d8058c0d8778f7dda7547409cd77d6c378058c0075850bdda754740e4b4f171378058c0e95212c8db754740af5fb01b368058c0364c7ed5db75474020bcd122368058c0659cd035dd754740cd6152d7358058c024db5438dd75474097d8c6e9358058c09fd623c3e0754740
  bbox:
  - -98.0038789
  - 46.9207303
  - -98.0032862
  - 46.9209923
publishable: true
---

# 07001341 — Valley City Municipal Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Photos PDF not digitized/placeholder; photos in Text PDF where present, labelled in evidence.

## Evidence + match decision

Valley City Municipal Auditorium (1936), 320 Central Ave S. Section 7 (Photos PDF not digitized; Text photos): two-story brown brick/limestone Art Deco, facing east, 92ft N-S x 156ft E-W incl. stage/stair, two entrance stairs with 1995 elevator addition between, three door bays with divided glass to 15ft, limestone trim/coping, flat tar/gravel roof, rear stage west. Footprint point-in 45x29m = 156x92ft, named Connect Church (reuse). Front east (+u).

Chosen GERS `46bab521-a603-491d-b6a3-62a519846730` v2, score 90.0, 0.0m from
NRHP point, 1152.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in score 90, dims = nomination; Connect Church is reuse name.
Anchor = footprint ring vertex-mean (-98.00358571000001, 46.920862795), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.6m, total 11.0m. Eave/parapet 9.6m two stories + basement, central bay 11m; Overture height 7.12m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): limestone Art Deco trim strengthened (coping/belt/foundation bands, front piers, stepped central parapet) and the tall divided-glass entrance bays made explicit to ~15ft with limestone surrounds and geometric mullion grids — two surviving bays flanking the 1995 elevator bay, reading as the original three-bay rhythm; dark glazing replaces pale accent. Regular side-window rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
