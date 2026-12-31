---
nrhp_ref: '80002924'
name: Pierce County Courthouse
state: north-dakota
county: Pierce
city: Rugby
address: In Rugby
gers_id: 9d875e52-5a7b-44dd-aaa7-9db1ed838038
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Dome raised and
  brick/jail block read better, but dome is still a low cone without paired columns/bull's-eyes/belvedere;
  merged footprint fails fit.
lon: -99.99116513142857
lat: 48.368239702857146
eave_height_m: 11.6
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002924
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Dome raised and
    brick/jail block read better, but dome is still a low cone without paired columns/bull's-eyes/belvedere;
    merged footprint fails fit.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -99.99116513142857
  lat: 48.368239702857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000240000001b9c887e6dff58c0726083cf202f48401b9c887e6dff58c096647847212f48405789c3e36cff58c096647847212f48405789c3e36cff58c0c5e2dccb222f4840103922846cff58c0c5e2dccb222f4840103922846cff58c0b79e7cd5252f48405789c3e36cff58c0b79e7cd5252f48405789c3e36cff58c098518770272f4840bb8d171c6fff58c098518770272f4840bb8d171c6fff58c051cd9b79282f484025ae635c71ff58c051cd9b79282f484025ae635c71ff58c098518770272f484036864a6d73ff58c098518770272f484036864a6d73ff58c0f35a09dd252f4840d10259f473ff58c0f35a09dd252f4840d10259f473ff58c0ada00ed0222f484036864a6d73ff58c0ada00ed0222f484036864a6d73ff58c096647847212f48407fc8b66771ff58c096647847212f48407fc8b66771ff58c0e3a59bc4202f484038dd0dfd6eff58c0e3a59bc4202f484038dd0dfd6eff58c096647847212f4840d345afab6eff58c096647847212f4840d345afab6eff58c0726083cf202f484015353dcd6eff58c0726083cf202f484015353dcd6eff58c0797f1711202f48400f4757e96eff58c0797f1711202f48400f4757e96eff58c0d931642b1e2f4840b0b783c76dff58c0d931642b1e2f4840b0b783c76dff58c0387c1c171f2f48401b9c887e6dff58c0387c1c171f2f48401b9c887e6dff58c031d351691f2f4840519bddff6cff58c031d351691f2f4840519bddff6cff58c02bb4bd27202f48401b9c887e6dff58c02bb4bd27202f48401b9c887e6dff58c0726083cf202f4840
  bbox:
  - -99.9914523
  - 48.3681082
  - -99.9909983
  - 48.3684227
publishable: false
---

# 80002924 — Pierce County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Pierce County Courthouse (1908 Buechner & Orth), Rugby. Section 7 viewed
(Photos PDF exterior pages beyond interiors): chocolate-brown stone foundation,
lighter brown brick walls, metal cornice+pediment each elevation; tall dome
paired stone columns at angles, exaggerated entablature, bull's-eye cardinal
apertures, belvedere finial; front facade single columns flanked brick pilasters
lamp-motif medallions, metal frieze Pax/Lux + name (not lettered), limestone
entrance surround rosettes/keystone low arch, ornate metal light standards;
jail/sheriff residence SE two-story hip roof hipped dormers all slopes, same
brick, brick-column porches S/W, corbeling, dentiled cornices, polygonal brick
chimney east.

Chosen GERS `9d875e52-5a7b-44dd-aaa7-9db1ed838038` v2, score 56.7, 1.6m from
NRHP point, 780.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: score 56.7 name Pierce County District Court 1.6m; pavilion core + SE jail tail matches nomination (jail SE), merged so held.
Anchor = footprint ring vertex-mean (-99.99116513142857, 48.368239702857146), never the NRHP point.
Status: held pending judge; held: merged footprint: 781m2 polygon includes SE jail/sheriff residence tail; courthouse core modelled N portion, jail modelled low SE and flagged, anchor unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.6m, total 19.8m. Basement+2 stories cornice 11.6m/dome belvedere 19.8m; Overture height 9.72m. Front S pavilion inferred, jail SE.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

brown-brick colour + wall factor, tall dome with paired angle columns/entablature/4 bull's-eyes/belvedere, front columns+pilasters+medallions+frieze, jail S/W brick-column porches + dormers all slopes; merged-footprint caveat unchanged.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
