---
nrhp_ref: '84003057'
name: Melson-Oldham Cabin
state: new-mexico
county: taos
city: Red River
address: SE of Red River
gers_id: bcd418ee-b320-4ab3-a041-5e10cbde27a8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.38741347
lat: 36.68861165
eave_height_m: 2.7
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003057
sculpt: sculpt.py
anchor:
  lon: -105.38741347
  lat: 36.68861165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000028f38fbec9585ac070b0373124584240804f62c6ca585ac08d614ed026584240a96cb30ccc585ac01146a286255842401b289595cb585ac09a5df75624584240f1a54b5acc585ac0d000289023584240278e97c9cb585ac09578e51f2258424028f38fbec9585ac070b0373124584240
  bbox:
  - -105.3874727
  - 36.6885414
  - -105.3873135
  - 36.6886845
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8d9336c-c46a-4b8b-ba4c-eb2857c5f2fd
  judge_agent: a20b998c-6845-4f84-9089-d4cd2f2710fb
  fix_agent: 645ee873-8826-447a-8a6e-b7408728e9c0
  rejudge_agent: 3bef84d5-fae2-4d57-b961-cc1fa3110749
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003057 — Melson-Oldham Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Melson-Oldham Cabin: one-story square single log pen c.17x19ft, square-hewn beams half-dovetail notched, gabled plank roof tar paper, centered vertical board-and-batten east door, small square 4-light fixed window south of door, double-hung window in north gable, plank/log-slab shed room at rear, 1952 vertical log-slab extension to south gable, porch overhang north end. Photo viewed: half-dovetail notching NE corner (exterior photo pages slow to render; form from Section 7).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed (cache-nm8).

## Match decision

Chosen GERS `bcd418ee-b320-4ab3-a041-5e10cbde27a8` v4, score 33.1, dist 6.9 m,
area 118.2 m², name None, evidence ['dist 6.9m'].
Top candidate score33.1 dist6.9m area118.2m2 (nearest <=25m) - pen 5.2x5.8m + shed/extension consistent with footprint; margin 23 over next.
Anchor = footprint ring vertex-mean (-105.38741347, 36.68861165), never the NRHP point
(-105.38739684499996, 36.68848528600006).
Footprint problem: shed room + 1952 extension merged.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.53×12.41 m plan on footprint axes
   (u at 228.7°, front at +v), gable_u roof, eave 2.7 m / total 4.8 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: documented features in sculpt.py stage-3 block (portal/towers/buttresses/chimneys as applicable).

Heights: eave 2.7 m / total 4.8 m from nomination form and
photo proportion. Gaps/inference flagged above; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — held awaiting independent judge.

## Stage 5 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Ashlar replaced by horizontal log courses; square pen with centered east door, small 4-light window, north gable window on gable face, porch overhang on columns; shed room and 1952 extension stepped separately. Remaining: extension placement inferred from merged footprint.

## Stage 6 fix (2026-12-30, awaiting re-judge; no new scores claimed)

Stage-5 regression fixed: 1952 extension moved to the south gable and the shed room to the rear, so the centered east door and small 4-light window face is fully exposed with openings proud on that wall; north gable window, porch overhang on columns, bolder chinking bands over horizontal log texture with explicit baseColorFactor. Shed/extension placement inside the merged footprint is inferred, not documented fact. Remaining: merged footprint.
