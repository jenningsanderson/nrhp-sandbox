---
nrhp_ref: '77001025'
name: Griggs County Courthouse
state: north-dakota
county: Griggs
city: Cooperstown
address: Rollin Ave.
gers_id: abfbde35-5014-4196-bc83-37970267850e
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Red brick, lozenge
  panels and banding now read, but NE stair-tower spire/vane is still low and multi-hipped roof dominates
  the ornate elevations.
lon: -98.12465171
lat: 47.44196751
eave_height_m: 10.8
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001025.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001025.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001025
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Red brick, lozenge
    panels and banding now read, but NE stair-tower spire/vane is still low and multi-hipped roof dominates
    the ornate elevations.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.12465171
  lat: 47.44196751
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000299428cfc8758c0cc913aa693b84740e465f272fd8758c037d263a593b84740ef86d970fd8758c0bd94151e8fb84740bcad9921fa8758c07bd399208fb84740860d0522fa8758c0da1d520c90b84740642c89a2f68758c0995cd60e90b84740580ba2a4f68758c0aed4b32094b847403f64dbb3f88758c08555061f94b847400ac446b4f88758c03da3080495b84740ccf8ad8cfc8758c0e9a4ad0095b847400299428cfc8758c0cc913aa693b84740
  bbox:
  - -98.1248443
  - 47.4418676
  - -98.1244284
  - 47.4420476
publishable: false
---

# 77001025 — Griggs County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Griggs County Courthouse (1884), Rollin Ave, Cooperstown. Section 7 + Photos
1-2 viewed: originally 91x48ft, 2-story raised basement, stone foundation, red
brick red mortar, white-brick recessions with black lozenge patterns under
2nd-story windows, white banding, dark water table, pilasters, corbel table
arcaded pointed arches at eaves, gables on all four elevations interrupting
multi-hipped cedar-shingle roof, round-arch gable windows, segmental-arch 1st/2nd
openings, flat basement lintels; stair tower NE corner pyramidal roof, ornate
vane, gabled dormer oculus each slope, entrance gable fanlight door; 1918 brick
vault rear south, 1960 brick auditor addition SW corner.

Chosen GERS `abfbde35-5014-4196-bc83-37970267850e` v2, score 90.0, 0.0m from
NRHP point, 527.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint 527m2, bbox 31.3x19.9m contains 91x48ft original + SW 1960 addition + S vault; named 76.7x23.1m footprint S rejected as merged courthouse-square fabric.
Anchor = footprint ring vertex-mean (-98.12465171, 47.44196751), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.8m, total 19.5m. Raised basement+2 stories eave 10.8m/multi-hip ridge 14.6m/NE tower spire 19.5m from 1976 photos; Overture height 5.21m is mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

red-brick colour + wall factor, raised NE tower with tall pyramidal spire/vane, white-brick lozenge panels with dark centres N+S, white banding, pilasters, corbel arcade, lowered hip roof.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
