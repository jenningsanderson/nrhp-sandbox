---
nrhp_ref: '77000731'
name: Faribault County Courthouse
state: minnesota
county: faribault
city: Blue Earth
address: 415 N. Main
gers_id: 1e0f7f58-d7d0-43fe-b24e-60db44bea475
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.1030778
lat: 43.64242027
eave_height_m: 11.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000731
sculpt: sculpt.py
anchor:
  lon: -94.1030778
  lat: 43.64242027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000001c5e10919a8657c0ffb858ac3cd2454087f7c19e9b8657c052b7b3af3cd245402d509ced9b8657c01771f03b3cd24540e03f27ce9b8657c090cd9f8037d24540a4f6c7209c8657c07f349c3237d24540d4916d2a9c8657c0143c2aa336d245406fccfcb49b8657c0a971ca3736d245402e6a41399b8657c05bd4827236d245406090f469958657c020741ab336d245408a26ab7d958657c06b195f6a3ad2454084807c09958657c0b2c524123bd24540546f0d6c958657c01dbe96a13bd24540f5abefb2958657c0a0408e9c3bd2454042a55bc0958657c081c586133dd245409516e41d968657c05ed5fe733dd245401e28017b968657c0930266193dd2454095891178968657c0944a1d893cd245403abf72ce998657c0bd9bb8663cd24540581d39d2998657c034fa2c2a3dd245401cd4d9249a8657c01c1483763dd24540879e39909a8657c00a7b7f283dd245401c5e10919a8657c0ffb858ac3cd24540
  bbox:
  - -94.1032816
  - 43.6422796
  - -94.1028465
  - 43.6425007
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000731 — Faribault County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1891-92 Richardsonian Romanesque, 3 storeys on high Kasota-stone basement, red brick+rusticated stone, 6-storey corner tower with gabled roof, semicircular bays/secondary towers, central 3-storey gabled entry bay with twin Syrian arches on granite column, 2nd-level 3-bay loggia, 4 lunettes, red tile roof, cupola removed 1960, rear brick addition via 1-storey link. Photo rear view viewed.

## Match decision

Chosen GERS `1e0f7f58-d7d0-43fe-b24e-60db44bea475` v2, score 90.0, dist 0.0 m,
area 662.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint, area 662m2 incl rear addition; main block modelled forward, lower rear addition behind.
Anchor = footprint ring vertex-mean (-94.10307780, 43.64242027), never the NRHP point [-94.10318460899998, 43.642342066000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.1×24.4 m frame (u at 0°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented; lettering not modelled.

Heights eave 11.5 m / total 15.5 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 77000731 (mn20j, independent judge, not sculptor)

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: central 3-storey gabled entry bay/loggia and 6-storey corner tower are tokenised on a plain hip-roof slab; rear addition dominates
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 text and Photos PDF from cache-mn20, candidate.gltf render (pipeline/render_gltf_png.py), README match decision and sculpt.py palette/features compared. No sculpt.py edits by judge.

Critique: Arched front rhythm, twin entry arches, lunettes, red brick/tile and stone band are present in script, but render reads as a long institutional block: semicircular bays/secondary towers, rusticated basement, Syrian-arch depth and tower height/proportion are not legible. Footprint score-90 point-in, 662m2 incl. rear addition, modelled forward/rear.

Regression/detail check: stage-3 candidate checked for window regularity/bay rhythm and silhouette details (towers/spires/finials, signage, chimneys, dormers, porches) against nomination/photo; token, floating, misplaced or absent details are counted above, and complexity without evidence was not credited. Unseen elevations follow documented rhythm only where stated in README and were not credited as photo-verified.
