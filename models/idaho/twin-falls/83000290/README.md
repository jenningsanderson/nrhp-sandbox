---
nrhp_ref: '83000290'
name: Schick, Henry, Barn
state: idaho
county: twin-falls
city: Buhl
address: SE of Buhl
gers_id: e0e044f3-302c-4021-95b8-6e49ce085456
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.712431625
lat: 42.579317
eave_height_m: 4.6
total_height_m: 13.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000290
sculpt: sculpt.py
anchor:
  lon: -114.712431625
  lat: 42.579317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000045f12a6b9bad5cc04c8c65fa254a45405d33f9669bad5cc05e2ba1bb244a4540c03fa54a94ad5cc0ff2268cc244a4540c03fa54a94ad5cc040deab56264a45408f39cfd897ad5cc06f62484e264a454077f700dd97ad5cc0b4722f302b4a45403a77bb5e9aad5cc0e4f6cb272b4a454052b9895a9aad5cc04c8c65fa254a454045f12a6b9bad5cc04c8c65fa254a4540
  bbox:
  - -114.712611
  - 42.579246
  - -114.712176
  - 42.579443
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000290 — Schick, Henry, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Henry Schick Barn: T-shaped two-story balloon-frame, flared gambrel roof, nine-foot concrete walls, 68.5ft long x 36ft wide x 38ft tall, weathered wood siding with gray-green paint. South gable milk-room extension, cowsheds both sides, concrete silo with onion dome rising from milkroom west, square hay hood over bottom-hinged hay door, two sash each side of hay door, three 12-light fixed windows + door first floor south, eight fixed windows east facade, five west, two onion-domed cupolas on tin roof. Photo from southeast with silo left.

## Match decision

Chosen e0e044f3 v4 score90 point-in-footprint area386.1m2 35.7x21.7m includes cowsheds/silo yard; documented barn 20.9x11.0m modelled inset with extensions, footprint_problem too-big.
Anchor = footprint ring vertex-mean (-114.712431625, 42.579317), never the NRHP point
(-114.71242378299996, 42.57936349400006).
Overture 2026-12-16.0, GERS e0e044f3-302c-4021-95b8-6e49ce085456 v4, score 90.0,
dist 0.0m, area 386.1m2.
footprint_problem: too-big

## Model / rounds / palette / heights

1. Massing: footprint-rooted 11.0x20.9 m model on footprint axes
   (u/front width at 90.4°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): True flared gambrel: smooth single-quad lower/upper slopes both sides, closed gable-end profiles; onion domes (lathe strips) on silo and both cupolas; T-plan milk room south, cowsheds both sides at documented scale; square hay hood/door, sash pair and 8 east / 5 west fixed windows regular and flush; 9 ft concrete lower walls as light band. Barn ridge 11.6 m (38 ft), silo onion top 13.35 m. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-big — cap stands; documented 68.5x36 ft barn inset in the cowshed/yard footprint, extensions approximate.

Heights eave 4.6 m / total 13.35 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.58, 0.6, 0.52, 1], roof [0.62, 0.62, 0.6, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Cowshed extents approximate within oversize footprint; onion domes as cone+cyl. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2/3/3/2.5 = 2.70. Largest discrepancy: Gambrel flare is invented zigzag band; onion domes/silo and cowsheds crude. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-big — cap stands; documented 68.5x36 ft barn inset in the cowshed/yard footprint, extensions approximate.

## Fix round (stage 6, 2026-12-31)

True two-slope flared gambrel: steep lower slope (~61 deg, eave 4.6 to mid 7.8 m, inset 1.4 m) and shallower upper slope to ridge 11.5 m (38 ft documented), replacing the equal-slope straight slab; cowsheds demoted so the barn dominates the too-big footprint; cupolas reseated on the ridge. Cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
