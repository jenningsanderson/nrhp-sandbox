---
nrhp_ref: '80004035'
name: Suit, Samuel Taylor, Cottage
state: west-virginia
county: morgan
city: Berkeley Springs
address: WV 9
gers_id: 930fc820-04cc-4372-bbef-83c58afc9417
overture_version: 2
status: finished
held_reason: null
lon: -78.23001176086957
lat: 39.6273425
eave_height_m: 8.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004035
anchor:
  lon: -78.23001176086957
  lat: 39.6273425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000008935a671b98e53c025c742194fd0434059219b9aba8e53c068661cd94bd04340efa18ed8b88e53c0e0e46d5b4ad0434042cefbffb88e53c00a3609394ad043408f0c8343b98e53c0f26904d149d043401ec76a4eb98e53c0ab19637149d0434036f22f38b98e53c0f25597f848d043408aab6f05b98e53c0b138f7b248d04340e9407b9ab88e53c07c8159a148d0434054258051b88e53c0e7ef94c448d04340ba1b9f24b88e53c0c904fc1a49d04340ba1b9f24b88e53c016889e9449d04340a2f0d93ab88e53c09361cbe149d04340fb4f487cb88e53c02db0c7444ad04340a8e15b58b78e53c0d8d30e7f4dd043402b0593d1b78e53c031618fe44dd043407f1d9320b78e53c072a609db4fd04340e49de85fb78e53c013cce20f50d04340a3f611aeb68e53c0be51860552d04340968ad706b88e53c011c0722953d043405b892fc9b78e53c0d5e940d653d04340965929a9b88e53c03a0bd69354d043406b025658ba8e53c09c25b7dc4fd043408935a671b98e53c025c742194fd04340
  bbox:
  - -78.2301394
  - 39.6272165
  - -78.2298999
  - 39.6275811
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004035 — Suit, Samuel Taylor, Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

1885-91 Berkeley Castle, two-story rectangle solid coursed rock-faced stone masonry against hillside, dominating southeast facade 3-story round tower with rectangular windows first/second levels and circular openings third, three relief crosses, continuous crenelated parapet corbeled above square billet, wood cornice/parapet, porch across entrance elevation with square stone posts, smaller corner turret, stone chimneys. Section 7 + Photos viewed (round crenelated tower, rock-faced stone, entrance porch).


## Match decision

Top candidate score 110.2, exact name, point-in-footprint, 414.3 m2 incl. tower/porch trace. Accepted, flagged partial trace.
Anchor = footprint ring vertex-mean (-78.23001176086957, 39.6273425),
never the NRHP point [-78.23008835299999, 39.62730960700003]. Footprint 414.3 m2,
dist 0.0 m, score 110.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Samuel Taylor Suit Cottage. Footprint problem: partial: tower/porch trace in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 13.2 m. Eave 8.6 m / total 13.2 m tower from two tall stories (17-ft ballroom) + 3-story tower photo; Overture height 5.82 m not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Held pending independent judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 80004035 Suit, Samuel Taylor, Cottage

Independent judge (did not sculpt). Evidence: cache-wv7 Text Section 7/Photos (Berkeley Castle, 2-storey coursed rock-faced stone rectangle, 3-storey round SE tower rect windows/circular third-level openings, continuous crenelated parapet, entrance porch square stone posts, smaller turret); README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.0 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 3.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.5 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 4.0/3.0/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Entrance porch and three relief crosses are not readable in render and facade openings are sparse dark slots, though tower/turret/crenellation/stone massing identify the castle.
footprintProblem: partial

Specific fix instructions:
- Bring entrance porch/posts to visible elevation fidelity and add relief-cross marks; add window surrounds/shutters if photos show them.
- Keep tower/porch trace flagged partial; do not enlarge main block beyond footprint.
