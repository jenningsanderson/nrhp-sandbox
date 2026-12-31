---
nrhp_ref: '06001241'
name: Shirley Opera House
state: kansas
county: rawlins
city: Atwood
address: 503 Main St.
gers_id: 9ab56b26-22ca-474c-90d9-2015fb78a4a9
overture_version: 1
status: finished
held_reason: null
lon: -101.04064575
lat: 39.807841
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001241
sculpt: sculpt.py
anchor:
  lon: -101.04064575
  lat: 39.807841
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008e7b4ed5984259c0ab1a29006be7434010f571239b4259c076638bee6ae74340c800f50b9b4259c08643caaa63e743404787d1bd984259c0bbfa67bc63e743408e7b4ed5984259c0ab1a29006be74340
  bbox:
  - -101.0407189
  - 39.8077291
  - -101.0405726
  - 39.8079529
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 06a96b1a-5fc6-4cf2-8952-8ab3995a5478
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001241 — Shirley Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read in full (rich exterior description, dimensions 43x78 ft). Photos PDF is the not-digitized placeholder; Mapillary search 300 m returned 0 panoramas. Text-only evidence, flagged.

1907 two-story red-brick commercial block/opera house, front (south) 43 ft wide x 78 ft deep, limestone foundation, red brick upper front, light gray/cream stucco east/west/north walls, metal roof with stair-step slope to north, two recessed south entrances flanked by four 6-pane plate-glass display windows, two 3-sash pressed-metal oriel windows above entrances with two central double-hung windows, cast-iron compound pilasters, brick corbels, overhanging decorative metal cornice, exterior concrete stair on east to second-floor opera house with landing, 3 exposed east double-hung windows, north rear door/window and upper steel door, no chimneys above roofline now. NPS Photos PDF not digitized; Section 7 text read in full. Mapillary: no panoramas within 300 m.

## Match decision

REJECTED point-in-footprint 030500dc-4528-45cc-b8b7-3b9099d53a1a 'Lewis Beims & Holster' (score 90.0, 544.7 m2) — that is the lawyer's office east of the opera house. Chosen 9ab56b26-22ca-474c-90d9-2015fb78a4a9 v1 named 'Shirley Opera House' in OSM, score 50.7, dist 14.3 m, area 296.7 m2, 12.5x24.7 m vs documented 43x78 ft (13.1x23.8 m), post office footprint immediately west — name+size+neighbour convergence. Identity confidence high despite NRHP point falling in the eastern neighbour.
Anchor = footprint ring vertex-mean (-101.04064575, 39.80784100), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 1.1°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: bands/cornices, porch/stair/columns, foundation as documented; lettering not modelled.

Heights eave 8.2 m / total 9.0 m. Eave 8.2m/total 9.0m inferred from two tall storeys + opera hall in Section 7; no Overture height on chosen footprint.
Palette wall [0.55, 0.26, 0.2, 1], roof [0.45, 0.47, 0.5, 1], accent [0.16, 0.18, 0.2, 1], texture brick.
Gaps/inference: NE 1940s/50s concrete-block additions lie outside the Overture footprint and are not modelled. Heights inferred. Oriel/stair simplified. No photos viewed (not digitized).

## Judge reviews

# Judge — 06001241 Shirley Opera House (independent judge, did not sculpt)

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The east exterior stair is a solid stepped block ending at a railed landing and the documented NE concrete-block additions are omitted, so the east elevation is materially simpler than Section 7 describes.
footprintProblem: none

Evidence checked: Section 7 text in cache-ks1-3 (Photos PDF not digitized, text-only, no Mapillary); candidate.gltf render. Wall colour is carried by texture.
Critique: Massing/roof 4 — two-storey 43x78 ft block with metal roof sloping/stair-stepping north and front cornice parapet. Openings/bays 4 — four display windows, two recessed entrances, two 3-sash oriels, central pair, three east upper windows, north doors as documented. Features 3 — oriels, pilasters, corbel bands and stair present but boxy/simplified; additions omitted. Materials/color 3 — red-brick south front against cream stucco sides is the right split, metal roof grey; trim-as-stucco is approximate. Footprint fit 4 — named footprint, 12.5x24.7 m vs documented 13.1x23.8 m, wrong point-in-footprint neighbour correctly rejected.
Regression/detail check: Front symmetry and window regularity preserved, no overlapping complexity; correctly no chimneys above roofline; no invented signage/dormers.
