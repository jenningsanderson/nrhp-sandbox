---
nrhp_ref: '100012548'
name: Sheyenne Bar
state: north-dakota
county: Eddy
city: Sheyenne
address: 114 Main St.
gers_id: 5c84739d-8b29-49c6-b45b-2494f0f18017
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stepped false front,
  sign board, awning storefront bays improved; Western identity still generic and nomination not digitized/duplicate-footprint
  ambiguity.
lon: -99.11942823333334
lat: 47.82708328333334
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012548.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012548.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012548
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stepped false
    front, sign board, awning storefront bays improved; Western identity still generic and nomination
    not digitized/duplicate-footprint ambiguity.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -99.11942823333334
  lat: 47.82708328333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003b9d75d7a3c758c0532ba798dee9474082bf0413a4c758c0a60f5d50dfe94740b00683c6a7c758c0ad623b29dde947405d39d620a7c758c0dd62d927dbe9474024a6fa84a2c758c0064ce0d6dde94740305118efa2c758c0eda7b51fdfe947403b9d75d7a3c758c0532ba798dee94740
  bbox:
  - -99.1196152
  - 47.8270006
  - -99.1192944
  - 47.8271275
publishable: false
---

# 100012548 — Sheyenne Bar

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Text and Photos PDFs not digitized (labelled); Mapillary 300m none. Web 2026-12-30: listed Jan 2026; also Rindy's Sheyenne Bar / Nugg's Place / Pool Hall; gathering place >120 years; front redecorated Western look during 1970s urban renewal; interior original tin ceiling/bar/layout. Modelled as one-story false-front Western storefront bar rooted in point-in footprint; front orientation SE approx.

Chosen GERS `5c84739d-8b29-49c6-b45b-2494f0f18017` v1, score 90.0, dist 0.0m,
area 158.0m2, sources ['OpenStreetMap']. Identity: held: point-in-footprint but duplicate-footprint ambiguity + not-digitized nomination.
Status: held — held: duplicate overlapping footprints (point-in 5c84739d chosen; clean rectangle fd0649f1 0.4m away is same building from another source, flagged, not grouped as second GERS); Text/Photos not digitized.
Anchor = footprint ring vertex-mean (-99.11942823333334, 47.82708328333334), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.4m, total 5.6m. False-front top 5.6m, eave behind 4.4m, estimated one-story storefront scale; no digitized dims.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs web summary, nomination not digitized): Western false-front identity — taller stepped false front (total 6.3m) with parapet caps, segmented sign board, storefront display bays with awning and bulkhead, pilasters only at bay divisions with corbel capitals (removed the 9-post row that crossed windows — regression fix). Awaiting independent re-judge.
