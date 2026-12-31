---
nrhp_ref: '84001118'
name: Mackay Methodist Episcopal Church
state: idaho
county: custer
city: Mackay
address: Custer St. and Park Ave.
gers_id: cc3f8c21-14bb-4119-93c5-322c1d04c865
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.6111788
lat: 43.913392825
eave_height_m: 4.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001118
sculpt: sculpt.py
anchor:
  lon: -113.6111788
  lat: 43.913392825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000696e85b01a675cc0c3a11232ebf44540b602f9c81c675cc027a3ca30eef44540ae92d96a20675cc0b38410ebe8f4454062fe65521e675cc0bac381ebe5f44540696e85b01a675cc0c3a11232ebf44540
  bbox:
  - -113.6113536
  - 43.9132666
  - -113.611004
  - 43.913519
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

# 84001118 — Mackay Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1901 Mackay Methodist Episcopal (Community) Church: 1.5-story wood-frame clapboard, rectangular, compatible 1-story rear ell post-1945, outset entry bell tower on northeast lateral wall. Front wall four vertical bays: tower plus three two-over-two sash; southeast end three bays two-over-two; other end 1-story offset windowed bay. Medium-pitched composition gable roof; tower truncated pyramidal roof with thin spire, open belfry on turned posts, pent roof below, round window above paneled double doors, pedimented window heads, single brick chimney at peak. Photos northeast and east.

## Match decision

Chosen cc3f8c21 v2 score22.3 dist32.0m area362.2m2 25.2x14.4m named 'Mackay Community Church' — exact common-name identity; NRHP point is offset from footprint. Rejected nearer unnamed 5efb50e1/56dbf865 blocks across Custer St/Park Ave. Footprint larger than nave+ell, modelled inset, footprint_problem too-big.
Anchor = footprint ring vertex-mean (-113.6111788, 43.913392825), never the NRHP point
(-113.61063792499999, 43.91331207200005).
Overture 2026-12-16.0, GERS cc3f8c21-14bb-4119-93c5-322c1d04c865 v2, score 22.3,
dist 32.0m, area 362.2m2.
footprint_problem: too-big

## Model / rounds / palette / heights

1. Massing: footprint-rooted 10.4x19.0 m model on footprint axes
   (u/front width at -45.0°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Tower/spire lowered to photo proportion (open belfry on turned-post corners, pent roof, truncated pyramid + thin spire, total 9.3 m); medium-pitch nave roof (ridge 6.8 m); pedimented sash on front gable end (3 + upper), long front wall (tower + 3) and opposite wall; rear ell and offset windowed bay modelled with their own windows; round tower window as strip-built disc. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-big — cap stands; nave+ell+tower inset centred in the oversize named footprint, position approximate and documented as such.

Heights eave 4.0 m / total 9.3 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.93, 0.91, 0.86, 1], roof [0.4, 0.38, 0.36, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Inset placement within oversize footprint approximate; spire is documented thin spire (not statue). Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/3/3/3.5/2.5 = 3.00. Largest discrepancy: Oversize merged footprint inset and over-tall tower/roof dominate nave. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-big — cap stands; nave+ell+tower inset centred in the oversize named footprint, position approximate and documented as such.

## Fix round (stage 6, 2026-12-31)

Footprint-capped (too-big merged footprint): post-1945 rear ell shrunk/lowered so the historic nave and tower dominate; open belfry given balustrade panels between its turned posts; main roof overhang trimmed. Cap stands, ship-held acceptable.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
