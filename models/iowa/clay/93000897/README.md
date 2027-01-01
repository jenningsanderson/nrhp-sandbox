---
nrhp_ref: '93000897'
name: Kirchner, Philip and Anna Parrish, Log House
state: iowa
county: Clay
city: Peterson
address: 4969 120th Ave.
gers_id: 4f9f493b-4fb3-484d-974c-b4da54053ec1
status: held
held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.20): log cabin form good but identity assumptive/unverified 32m from NRHP point, axis vs documented EW gables; unsure-match gate."
footprint_problem: unsure-match
lon: -95.34725725
lat: 42.92843275
eave_height_m: 2.7
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000897
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: "Independent stage-5 re-judge HELD below bar (mean 3.20): log cabin form good but identity assumptive/unverified 32m from NRHP point, axis vs documented EW gables; unsure-match gate."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.34725725
  lat: 42.92843275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000fb07910c39d657c074d2fbc6d7764540ad50a4fb39d657c032e36da5d77645403cdd79e239d657c081b4ff01d6764540a1d634ef38d657c0f2272a1bd6764540fb07910c39d657c074d2fbc6d7764540
  bbox: [-95.3472900390625, 42.92840576171875, -95.34722137451172, 42.928466796875]
publishable: false

---

# 93000897 - Kirchner, Philip and Anna Parrish, Log House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 3.20, HELD (see JUDGE.md).

## Evidence

Section 7: 1867 hewn-log one-room house, V-notched corners, chinking, stone foundation (later concrete skirt); door centre west, window centre south, door+window east (front), blind north, loft window centre of each gable end, 6/6 sash, wood-shingle roof, no fireplace/chimney. Summer kitchen/blacksmith shed removed c.1910. Photos: small log cabin, steep gable, protruding log ends.

## Match decision

REASSIGNED within candidates: assigned d5fb7ebb (118.3 m2, 10x11.8 m south) and baadc6d0 (91.4 m2 north) are farmstead house/barn scale, far larger than the one-room log cabin in photos; chosen 4f9f493b (26.5 m2, 5.2x6.0 m west) matches cabin scale. Identity still assumptive (32 m from NRHP point), anchor unverified; outline axis slightly NS vs documented EW gables: footprint_problem wrong-shape. Coordinator must update index GERS/version/anchor. Anchor = footprint ring vertex-mean (-95.34725725, 42.92843275), unverified;
never the NRHP locator point. **footprint_problem: wrong-shape** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): sash/doors regularised as solid panels; foundation skirt lowered and darkened to stone tone; chinking bands thinned; roof overhang reduced (eave shard). Identity/axis unverified - footprint unsure-match unchanged, no geometry claim on identity.

## Palette / heights

Wall [0.46, 0.34, 0.23, 1], roof [0.36, 0.3, 0.24, 1], accent [0.2, 0.24, 0.28, 1], texture wood
(baseColorFactor written). Eave 2.7 m, total 4.7 m.

## Gaps

Cabin identity on farmstead unverified; exact log dimensions not in nomination, modelled to footprint scale.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 2.5; mean 3.20. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: unsure-match. publishable: false.

Render vs Section 7/photo 1: hewn-log walls, thinned chinking, protruding log ends, steep wood-shingle gable, centre door, side/gable windows, lowered dark stone foundation and no chimney read well; sash solid. Deductions: door pale fragment, eave shard remains at right. Regression: log bands evidenced, not over-complication. Footprint gate: chosen 26.5m2 cabin-scale outline is assumptive identity 32m from NRHP point and axis contradicts documented EW gables, so unsure-match fit 2.5. Next: verify identity/axis on farmstead before geometry polish.
