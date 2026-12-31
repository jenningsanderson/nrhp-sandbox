---
nrhp_ref: '89001750'
name: US Post Office--New Rockford
state: north-dakota
county: Eddy
city: New Rockford
address: 821 N. First Ave.
gers_id: 1c9d184a-4c38-434b-a805-4dcf7cf3ff30
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Limestone band/panels,
  glass-block entry and eagle disc improved, but model roof reads as a large pyramid vs documented flat/composition
  roof; assumptive identity.
lon: -99.139410275
lat: 47.68087525
eave_height_m: 5.2
total_height_m: 5.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001750
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Limestone band/panels,
    glass-block entry and eagle disc improved, but model roof reads as a large pyramid vs documented flat/composition
    roof; assumptive identity.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -99.139410275
  lat: 47.68087525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ec1a88c0ecc858c0cf3c6f1926d74740ec1a88c0ecc858c05f45460724d74740581932c3ebc858c05f45460724d74740581932c3ebc858c0cf3c6f1926d74740a6bcb1fbe9c858c0cf3c6f1926d74740a6bcb1fbe9c858c0cc1022742bd7474009e9dfe4edc858c0cc1022742bd7474009e9dfe4edc858c0cf3c6f1926d74740ec1a88c0ecc858c0cf3c6f1926d74740
  bbox:
  - -99.1395199
  - 47.680787
  - -99.1392812
  - 47.6810136
publishable: false
---

# 89001750 — US Post Office--New Rockford

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1939 Starved Classicism, light tan smooth brick American bond, poured concrete foundation painted beige, wide matte limestone band + molding at top, limestone sills/panels under windows, eagle motif in aluminum over front entry with glass block behind, foursquare plan, dock extends south with long axis N-S, access from west, tall dark windows, flat/composition roof, chimney in rear photo. Lobby along north/west; front entry north. Section 7 + Photos read/viewed.

Chosen GERS `1c9d184a-4c38-434b-a805-4dcf7cf3ff30` v2, score 32.2, dist 7.8m,
area 357.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: held assumptive nearest: main block + south dock projection matches nomination plan.
Status: held — held: assumptive nearest <=25m (7.8m, score 32.2 <34).
Anchor = footprint ring vertex-mean (-99.139410275, 47.68087525), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 5.75m. Eave 5.2m one-story post office over foundation; parapet 5.75m; Overture height 4.319m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): wide limestone band with molding courses, limestone panels under front and side windows, glass-block entry panel with grid, eagle motif abstracted as circular background with stepped wings, entry surround pilasters. Regression check: tall-window rhythm kept regular. Awaiting independent re-judge.
