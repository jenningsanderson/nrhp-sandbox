---
nrhp_ref: 11000655
name: Robidoux, M.J. Lavina, House
state: colorado
county: adams
city: Aurora
address: 1615 Galena St.
gers_id: ec8a6f77-3976-41dc-8ce0-043e094bf825
overture_version: 1
status: finished
held_reason: null
lon: -104.86965924166667
lat: 39.74232994166667
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000655.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000655.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000655
sculpt: sculpt.py
anchor:
  lon: -104.86965924166667
  lat: 39.74232994166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000087e69546a7375ac05cf0582206df434087e69546a7375ac0d3c4967906df43409748b3c3a9375ac01586127706df43409748b3c3a9375ac0a488b1f105df434091cdfa39aa375ac00fc9daf005df4340fc0d2439aa375ac0c365153603df4340c7cc4fbba9375ac0c365153603df4340fd6ce4baa9375ac0814875f002df434033e83a43a7375ac04087f9f202df4340fe47a643a7375ac0759abb4c03df43407b0d66b8a6375ac00a5a924d03df4340da2ca8b9a6375ac0f1af2f2306df434087e69546a7375ac05cf0582206df4340
  bbox:
  - -104.8697648
  - 39.7422772
  - -104.8695508
  - 39.7423851
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000655 — Robidoux, M.J. Lavina, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (57pp photos embedded; Photos placeholder))

One-and-a-half-story cross-gabled Craftsman brick bungalow, decorative two-tone brickwork, asphalt shingle roof deep eaves knee braces. Full-width east front porch below front-gabled projection, four brick columns (battered outer, square inner) rusticated stone capitals, low brick porch wall stone cap, stone steps. Herringbone/chevron brick gable face paired rectangular windows alternating brick pattern. Divided-light leaded-glass transomed windows rusticated stone sills, tall stepped-back SE chimney.

## Match decision

Named Robidoux House score 48.2 at 9.8 m. Nearer unnamed 114 m² candidate at 3.3 m rejected: named footprint 18.3×11.9 m includes full porch and matches bungalow plan.
Chosen GERS `ec8a6f77-3976-41dc-8ce0-043e094bf825` v1, score 48.2, dist 9.8 m,
area 205 m², sources OpenStreetMap, USGS Lidar, Overture height 7.6.
Anchor = footprint ring vertex-mean (-104.86965924166667, 39.74232994166667), never the NRHP point [-104.86954778899997, 39.74219395700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×11.9 m block (u at 0.1°, front E), side-gable bungalow + front cross-gable porch.
2. Openings/features: leaded transom windows flanking entry, paired gable windows.
3. Refinement: brick porch columns/wall, chimney, knee-brace band.

Heights eave 4.6 m / total 8.2 m — Eave 4.6m/total 8.2m 1.5-story; Overture 7.6m close to ridge.
Gaps/inference: Rear dormer simplified. Mapillary not used.

## Judge reviews

# Independent judge — adams/11000655

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Two-tone/herringbone brickwork and leaded transoms not reproduced; porch columns coarse.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
