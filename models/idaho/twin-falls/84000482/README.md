---
nrhp_ref: '84000482'
name: Buhl IOOF Building
state: idaho
county: twin-falls
city: Buhl
address: 1014-16 Main St.
gers_id: 0cfe1be4-704b-4c57-9de4-2e883880ca77
overture_version: 2
status: finished
held_reason: null
lon: -114.76053798000001
lat: 42.59881299
eave_height_m: 10.8
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000482
sculpt: sculpt.py
anchor:
  lon: -114.76053798000001
  lat: 42.59881299
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000860b994a9b05cc0f89edb95a74c4540dd19b7e2acb05cc013020352ac4c4540ee9579abaeb05cc0035bca9ea94c45409cffb2d6abb05cc040e14790a54c4540364b1300adb05cc0a0c1a6cea34c4540ed331df0afb05cc021a8bf03a84c454056348c71b4b05cc0ae8f3d31a14c4540b83a00e2aeb05cc0e708cf3a994c454093dfa293a5b05cc0b6813b50a74c4540f8ccedb9a7b05cc038f8c264aa4c45400860b994a9b05cc0f89edb95a74c4540
  bbox:
  - -114.7610134
  - 42.5984262
  - -114.760106
  - 42.5990088
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000482 — Buhl IOOF Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; first fix would be stage 5).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920 Buhl IOOF Building, 1014-16 Main: three-story local basalt masonry, Commercial Style straight front level skyline, two corner piers, storefronts/entrances first level, horizontal concrete band lintels second level, regular one-over-one sash second/third with transoms third, large concrete lintels, decorative band above third windows with IOOF inscription centre, two attic vents, concrete cornice, cross patterns at pier tops. Dressed lava-rock facade, random rubble sides/back. 50ft wide x 120ft deep. Photo from south: four bays upper floors, altered storefront.

## Match decision

Chosen 0cfe1be4 v2 score90 point-in-footprint area2078.7m2 66.8x38.7m merged Main St block shared with Hotel Buhl (85002158) — duplicate GERS, each building modelled as documented-width inset at opposite ends (IOOF NE end by address), footprint_problem one-of-several. Parent must group shared GERS in index.
Anchor = footprint ring vertex-mean (-114.76053798000001, 42.59881299), never the NRHP point
(-114.760527261, 42.59886439600007).
Overture 2026-12-16.0, GERS 0cfe1be4-704b-4c57-9de4-2e883880ca77 v2, score 90.0,
dist 0.0m, area 2078.7m2.
footprint_problem: one-of-several

## Model / rounds / palette / heights

1. Massing: footprint-rooted 15.2x30.0 m model on footprint axes
   (u/front width at 45.6°, centre offset CU=11.0, CV=-2.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

Heights eave 10.8 m / total 11.3 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.3, 0.27, 0.25, 1], roof [0.36, 0.34, 0.32, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture stone.
Gaps: Inset position along merged block approximate by address order; lettering not modelled; flat slab roof behind parapet, peaked rear roof not visible/modelled low slab. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Awaiting independent judge (sculptor did not judge).
