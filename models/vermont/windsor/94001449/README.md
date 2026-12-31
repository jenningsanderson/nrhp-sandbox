---
nrhp_ref: '94001449'
name: Marsh, Charles, Law Office
state: vermont
county: Windsor
city: Woodstock
address: 72 Pleasant St.
gers_id: e22c9295-7b2c-43af-9703-d835a4cc86b5
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Documented 27x18ft
  main block with low hip, separate ell/wing volumes, left-bay entrance with gabled hood and centred side
  windows now read, no regression; still held: volumes are blank cream blocks, hood/outriggers barely
  legible, assumptive reassigned footprint.'
lon: -72.50606499999999
lat: 43.62657066666667
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001449
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Documented 27x18ft
    main block with low hip, separate ell/wing volumes, left-bay entrance with gabled hood and centred
    side windows now read, no regression; still held: volumes are blank cream blocks, hood/outriggers
    barely legible, assumptive reassigned footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 2
footprint_problem: assumptive-flagged reassignment (score 17.0, 23m); plan steps modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.50606499999999
  lat: 43.62657066666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009161156f642052c07670b03731d04540df32a7cb622052c0c30df8fc30d045409e4319aa622052c0991249f432d045405c3ae63c632052c0390a100533d04540aad72d02632052c0fc6f253b36d045409d0fcf12642052c00edb166536d045409161156f642052c07670b03731d04540
  bbox:
  - -72.50613
  - 43.626495
  - -72.506022
  - 43.62666
publishable: false
---

# 94001449 — Marsh, Charles, Law Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.3/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Modest one-story clapboard vernacular law office: 3x1-bay main block c.27x18ft, 3-bay-deep ell c.12x20ft, 3x2-bay wing c.16x16ft (Section 7).
- Hip roof cedar boards asphalt shingles, three-bay south facade entrance left bay, gabled hood on outriggers, one-bay east/west facades centered window.
- c.1920 shiplap garage rear separate. Photos viewed.

## Match decision

weak reassigned by size: e22c9295 (111m2) matches documented blocks; top 1252m2 footprint is merged neighbours, rejected. Chosen e22c9295-7b2c-43af-9703-d835a4cc86b5 score 17.0, dist 23.0m,
area 111.6m2, Overture height 4.6, name None,
evidence ['dist 23.0m']. Anchor = footprint ring vertex-mean
(-72.50606499999999, 43.62657066666667), never the NRHP point [-72.50581724599994, 43.62678198000003].
Footprint problem: assumptive-flagged reassignment (score 17.0, 23m); plan steps modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/hip 5.8m one story; Overture height 4.6m.
4. Judge gate (stage 3, HELD mean 2.3/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Law office rebuilt to documented scale and emphasis: 27x18 ft main block with low hip roof, 12x20 ft ell and 16x16 ft wing as separate lower volumes, three-bay south facade with left-bay entrance under a gabled hood on stepped outriggers, centred one-bay side windows, foundation and corner boards.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
