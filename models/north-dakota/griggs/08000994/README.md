---
nrhp_ref: 08000994
name: Oscar-Zero Missile Alert Facility
state: north-dakota
county: Griggs
city: Cooperstown
address: St. Hwy. 45
gers_id: 26a01b3b-541d-453b-934e-cd6d4c96937c
status: finished
held_reason: null
lon: -98.1269538
lat: 47.497677575
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000994
  photos_digitized: false
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.1269538
  lat: 47.497677575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d212d0e91e8858c0623e6a5db4bf4740e0bbcd1b278858c0b66ad784b4bf474045f70725278858c0c929f004b1bf4740d38ed1f01c8858c07c0272d3b0bf4740217134ec1c8858c00ae5338fb2bf47406e98b21d1d8858c09fa40a90b2bf4740219f46101d8858c084dacaa6b7bf4740383701e11e8858c0e91505b0b7bf4740d212d0e91e8858c0623e6a5db4bf4740
  bbox:
  - -98.1273892
  - 47.4975838
  - -98.1267653
  - 47.4977932
publishable: true
---

# 08000994 — Oscar-Zero Missile Alert Facility

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized (Photos PDF not digitized; Text PDF figures used).

## Evidence + match decision

Oscar-Zero Missile Alert Facility (1966 Minuteman), Hwy 45 Cooperstown.
Section 7 + Text-PDF Photo 1 viewed: Launch Control Support Building one-story
asymmetrical L, 150x75ft, wings west and north from slightly taller central
section, SE corner projects ~5ft, wood frame concrete slab, horizontally lapped
steel siding (ex-Transite), gabled asphalt-shingle roof with vents/stack/antennae;
main door south near SE corner, doors E/N/S none W, windows around (none W end,
most boarded), wrap-around security-office windows SE corner E+S bands; recreation/
generator/weight rooms north wing, bedrooms/kitchen west wing. Underground LCC
capsule and Vehicle Storage Building south not modelled.

Chosen GERS `26a01b3b-541d-453b-934e-cd6d4c96937c` v1, score 66.4, 3.6m from
NRHP point, 645.8m2, sources ['OpenStreetMap']. Identity: certain: polygon-overlap 1.00, L footprint 46.9x23.1m vs nomination 150x75ft; Vehicle Storage Building S and underground LCC/LCEB flagged not modelled.
Anchor = footprint ring vertex-mean (-98.1269538, 47.497677575), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 6.4m. One story eave 4.2m/ridge 6.4m, central section taller, from HAER photo in Text PDF. Photos PDF not digitized.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

steel-siding colour + wall factor, continuous wrap-around SE security-office bands, boarded-window pattern, capped roof vents + antenna crossbars/second mast.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
