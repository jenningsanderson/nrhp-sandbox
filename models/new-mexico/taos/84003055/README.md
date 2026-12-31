---
nrhp_ref: '84003055'
name: Mallette, Orin, Cabin
state: new-mexico
county: taos
city: Red River
address: W of Red River
gers_id: 8f0d3440-5dbc-4855-b005-753ac1f53646
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.42663042
lat: 36.70792001
eave_height_m: 2.9
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003055
sculpt: sculpt.py
anchor:
  lon: -105.42663042
  lat: 36.70792001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000de76a1b94e5b5ac0929ca7959d5a4240c5008926505b5ac0ebe7a8fe9c5a4240a22aa6d24f5b5ac04c6ce3f49a5a4240f0575c774e5b5ac04b242c859b5a4240ae68ce554e5b5ac01c8c22b59a5a4240807ad8b04b5b5ac04b8050cd9b5a42405ca159234c5b5ac0501dab949e5a424032daf4b14c5b5ac09dbaf2599e5a4240eb2a93d04c5b5ac02c5b35199f5a4240374f75c84d5b5ac0a94e07b29e5a42406dc1f7a34d5b5ac01a80b2ce9d5a4240439bd2b04e5b5ac05cb7f75f9d5a4240de76a1b94e5b5ac0929ca7959d5a4240
  bbox:
  - -105.426767
  - 36.7078463
  - -105.4264948
  - 36.7079803
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003055 — Mallette, Orin, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Orin Mallette Cabin: log cabin, west pen with log-slab sided additions (saddle-notched logs in photos), building measures 85ft9 x 35ft6 at greatest length/width; digitized Text PDF contains only Item 8/10 continuation (description page not in file), so form from photos + dimensions: horizontal log walls, gabled roof, small multi-light windows. Photos viewed: interior south wall of west pen, NE corner saddle notching.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `8f0d3440-5dbc-4855-b005-753ac1f53646` v2, score 90.0, dist 0.0 m,
area 216.9 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Top candidate score90.0 point-in-footprint area216.9m2 bbox c.24x15m vs documented 26.1x10.8m - convergent, additions merged.
Anchor = footprint ring vertex-mean (-105.42663042, 36.70792001), never the NRHP point
(-105.42667990199999, 36.707913262000034).
Footprint problem: additions merged; description page missing from digitized text.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.24×13.42 m plan on footprint axes
   (u at 22.8°, front at +v), gable_u roof, eave 2.9 m / total 4.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 2.9 m / total 4.6 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Ashlar replaced by horizontal log-course texture + modelled chinking course bands; west pen and east log-slab additions stepped separately within footprint; multi-light windows/door on pen faces; brick chimney. Remaining: description page missing from digitized text; addition split inferred.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

West log pen made dominant; east log-slab additions split into two stepped, demoted volumes with gaps; multi-light windows/door enlarged and proud on the log wall faces, bolder chinking course bands over horizontal log texture with explicit baseColorFactor, brick chimney enlarged. Addition split inside the merged footprint is inferred placement (description page missing), not documented fact. Remaining: merged additions.
