---
nrhp_ref: '82001312'
name: Fargo Theatre Building
state: north-dakota
county: Cass
city: Fargo
address: 314 Broadway
gers_id: b0b4874a-0593-4d1b-9dad-f9f654520801
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Marquee and vertical
  sign tower now present but tower short/thick vs tall FARGO sign in photo; nine arches small.
lon: -96.78812095
lat: 46.879610875
eave_height_m: 10.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001312.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001312.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001312
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Marquee and vertical
    sign tower now present but tower short/thick vs tall FARGO sign in photo; nine arches small.
  sculptor_agent: f9b92124-4504-4729-a0e4-e070142d96bf
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -96.78812095
  lat: 46.879610875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008db62a896c3258c0dc18969a98704740ab14f18c6c3258c01673c6e699704740b3bb9b02743258c082b3efe599704740f448cd68753258c082b3efe59970474029e96168753258c0de585018947047401e728e95733258c0de58501894704740e0b4858c6c3258c07318271994704740b735d88a6c3258c0bf95911f967047408db62a896c3258c0dc18969a98704740
  bbox:
  - -96.7884161
  - 46.8795195
  - -96.7878745
  - 46.8796967
publishable: false
---

# 82001312 — Fargo Theatre Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1926 Fargo Theatre: 2-story red face brick, 72ft Broadway frontage, limestone base, symmetrical facade, central box office/entrance flanked by shops/exits, nine arched 2nd-level windows with stone hood molds/keystones and herringbone tympanums, dentil cornice, marquee and tall vertical sign; photo viewed.

Chosen GERS `b0b4874a-0593-4d1b-9dad-f9f654520801` v1, area 812.1m2, sources ['OpenStreetMap'].
Identity: held: reassigned to named Fargo Theatre footprint; point-in 300 Broadway (6-story) rejected as wrong building. Status: held pending judge.
Anchor = footprint ring vertex-mean (-96.78812095, 46.879610875), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.0m, total 16.0m. Front face: E.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-l (stage-4 gate) HELD, mean 2.6: "Marquee and tall vertical FARGO sign tower—the identity features—absent; nine arched windows weak." Stage-5 fix in `sculpt.py` `refine()`: projecting marquee with bulb blocks, tall dark vertical sign tower with five letter blocks to total height, regular nine-arch E window row, limestone base and dentils. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge.
