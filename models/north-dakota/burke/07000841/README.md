---
nrhp_ref: 07000841
name: Metzger, William E., House
state: north-dakota
county: Burke
city: Portal
address: 112 Makee St.
gers_id: bdfaa3f5-dbbb-4f80-86d8-11eda8d75570
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Centred gables,
  porch and art-glass improved, but merged 342 m2 footprint (house+porch+garage vs 34x32 ft plan) with
  unverified anchor fails footprint fit.
lon: -102.55359617500001
lat: 48.997347125
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000841.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000841.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000841
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Centred gables,
    porch and art-glass improved, but merged 342 m2 footprint (house+porch+garage vs 34x32 ft plan) with
    unverified anchor fails footprint fit.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -102.55359617500001
  lat: 48.997347125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001c881ba66ca359c0cc834fceab7f484069f118d46da359c0500c7f3caa7f484003f85dc76ea359c0ea6ee877ab7f4840df1b430070a359c08b3ed5d7a97f48405036e50a6fa359c0339de799a87f484056ab652170a359c039d62027a77f4840631a3c026ea359c005b52968a47f48403518d9846aa359c0d923d40ca97f48401c881ba66ca359c0cc834fceab7f4840
  bbox:
  - -102.5537189
  - 48.9972048
  - -102.5533764
  - 48.9974306
publishable: false
---

# 07000841 — Metzger, William E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

William E. Metzger House (1904-05 Queen Anne free classic), 112 Makee St, Portal.
Section 7 + Photos #2-7 viewed: balloon-frame clapboard, modified rectangular plan
34x32ft, asymmetrical facades, centered gable on each of four sides, steeply
pitched irregular hipped roof dominant front (NW) gable, asphalt shingles; porch
spans NW front, four tapered octagonal columns, no railing, dentil soffits;
granite foundation; drip-cap double-hung windows 9 per floor, art-glass windows,
three attic singles; two-story bay SE dining/master; SW side projection
(stair/service); central brick chimney; small pedimented back porch SE.

Chosen GERS `bdfaa3f5-dbbb-4f80-86d8-11eda8d75570` v1, score 90.0, 0.0m from
NRHP point, 341.9m2, sources ['OpenStreetMap']. Identity: point-in-footprint but merged/oversize; Queen Anne plan 34x32ft, NW porch, SE two-story bay located within NE portion of polygon.
Anchor = footprint ring vertex-mean (-102.55359617500001, 48.997347125), never the NRHP point.
Status: held pending judge; held: merged footprint: point-in 342m2 polygon spans house+porch+SW garage fabric (22x13m in house frame vs nomination plan 34x32ft); house modelled at NE portion, garage not modelled, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 10.6m. Two stories+attic eave 6.8m/ridge 10.6m from photos; plan 10.4x9.8m (34x32ft) within merged footprint. Frame u NE, v NW, front +v.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

clapboard wall factor, centred gables on all four sides + attic singles, hipped porch roof, stouter porch columns, dentils, art-glass front window; merged-footprint/anchor caveat unchanged (cannot fix in geometry).

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
