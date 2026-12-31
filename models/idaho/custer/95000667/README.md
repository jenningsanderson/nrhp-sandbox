---
nrhp_ref: '95000667'
name: Niece Brothers' Store
state: idaho
county: custer
city: Stanley
address: Ace of Diamonds St.
gers_id: e3a5a13d-f558-4340-a1ef-274467a1975e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.938852075
lat: 44.2164377625
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000667.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000667.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000667
sculpt: sculpt.py
anchor:
  lon: -114.938852075
  lat: 44.2164377625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002bd9565815bc5cc0f062ab15b71b4640e251cf2717bc5cc0c6e3fd13b71b464083328d2617bc5cc0bbcbeac2b41b4640e828acf916bc5cc0bbcbeac2b41b46405f8abcf616bc5cc0c4109436b01b46408ab37d2315bc5cc0824f1839b01b464013526d2615bc5cc0eb7d99deb41b4640cbb9145715bc5cc0eb7d99deb41b46402bd9565815bc5cc0f062ab15b71b4640
  bbox:
  - -114.9389133
  - 44.2163151
  - -114.9387902
  - 44.2165248
publishable: false
footprint_problem: unsure-match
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

# 95000667 — Niece Brothers' Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1919 Niece Brothers' Store, Stanley: 1.5-story log building, boxed corners, rectangular, concrete foundation, front-gabled corrugated-metal roof, shiplap gable faces, wooden porch with 1940s shed roof across main (south) facade, 1940 1-story rear log addition inset 3ft, enclosed utility porch west. Front about 27ft wide: six one-over-one sash in triple banks flanking central double doors with transoms, porch 6.5ft deep on four log posts, sliding window in front gable. East side two windows; rear addition picture/sliding windows, red brick chimney. Photos northeast and east/rear.

## Match decision

REJECTED top candidate 3c3f5e4c score39.9 named 'The Rod and Gun' — nomination says Rod and Gun Club is next door west, wrong building despite NRHP point inside it. Chosen e3a5a13d v1 score26.0 dist14.0m area205.6m2 23.2x9.7m east of it, assumptive nearest defensible <=25m on Ace of Diamonds St; 27ft front width and long store+rear-addition depth fit. footprint_problem unsure-match.
Anchor = footprint ring vertex-mean (-114.938852075, 44.2164377625), never the NRHP point
(-114.93907728099998, 44.21631588200006).
Overture 2026-12-16.0, GERS e3a5a13d-f558-4340-a1ef-274467a1975e v1, score 26.0,
dist 14.0m, area 205.6m2.
footprint_problem: unsure-match

## Model / rounds / palette / heights

1. Massing: footprint-rooted 8.4x21.5 m model on footprint axes
   (u/front width at 0.2°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): South storefront rebuilt: central double doors with transom, triple sash banks each side flush to the log wall, rectangular gable sliding window with light frame, porch shed roof on four log posts; east two windows; rear addition picture/sliding windows and brick chimney; west enclosed utility porch with door/window; invented side dormer removed. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: unsure-match — cap stands; assumptive match east of the rejected named neighbour, parcel/address identity still to verify.

Heights eave 3.6 m / total 7.4 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.45, 0.35, 0.25, 1], roof [0.55, 0.56, 0.57, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture log.
Gaps: Assumptive match after rejecting named neighbour; verify against parcel/address before index lock. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2.5/2.5/3.5/2.5 = 2.80. Largest discrepancy: Assumptive match unproven and storefront triple sash banks obscured/wrong. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: unsure-match — cap stands; assumptive match east of the rejected named neighbour, parcel/address identity still to verify.

## Fix round (stage 6, 2026-12-31)

Footprint-capped (unsure-match): triple sash banks flanking the double doors given pale frames to read under the porch, front-gable sliding window given a centre mullion, enclosed utility porch demoted, east/west and rear-addition openings added. Match remains assumptive; cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
