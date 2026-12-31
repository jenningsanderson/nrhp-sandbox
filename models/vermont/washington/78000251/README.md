---
nrhp_ref: '78000251'
name: Waterbury Center Methodist Church
state: vermont
county: Washington
city: Waterbury Center
address: VT 100
gers_id: 2603ecd7-5328-4542-af9f-6780bbd8967f
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White wooden two-tier
  tower, shuttered relieving-arch front windows and regular four-bay sides partly fix the stage-3 brick-tower
  discrepancy with no massing regression; still held because the fleche is a dark cone vs the white spire
  in the photo, the 1833 fan/date does not read, tower-front and side windows render as jagged leaning
  X-slashes.
lon: -72.71995944999999
lat: 44.38098886666666
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000251.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000251.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000251
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White wooden two-tier
    tower, shuttered relieving-arch front windows and regular four-bay sides partly fix the stage-3 brick-tower
    discrepancy with no massing regression; still held because the fleche is a dark cone vs the white
    spire in the photo, the 1833 fan/date does not read, tower-front and side windows render as jagged
    leaning X-slashes.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none major
sculpt: sculpt.py
anchor:
  lon: -72.71995944999999
  lat: 44.38098886666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000adb4d661162e52c095fa0d6ec6304640d15ca791162e52c0f68480d7c23046401a8e42ed122e52c0c676ad73c2304640f0f78bd9122e52c0d17a53ecc3304640c7928323122e52c0724408d9c33046400321fe06122e52c006b6eff6c5304640adb4d661162e52c095fa0d6ec6304640
  bbox:
  - -72.7201275
  - 44.3809342
  - -72.7198503
  - 44.3810556
publishable: false
---

# 78000251 — Waterbury Center Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 3.1, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Waterbury Center Methodist Church 1833: 2.5-story Federal brick church, 3-bay gable front, asphalt shingle roof, central double paneled doors with flat arch/radiating voussoirs flanked by 12/12 windows with relieving arches and shutters (nomination description).
- Wooden fan with 1833 date in gable; four-bay sides, stained-glass second-story windows 1894; two-tiered wooden tower topped with octagonal fleche.
- Footprint includes small east ell; main church + tower modelled.

## Match decision

confident (point-in-footprint, named Waterbury Center Community Church, score 109.7). Chosen 2603ecd7-5328-4542-af9f-6780bbd8967f score 109.7, dist 0.0m,
area 241.8m2, Overture height 5.191854953765869, name 'Waterbury Center Community Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.79 'Waterbury Center Community Church'"]. Anchor = footprint ring vertex-mean
(-72.71995944999999, 44.38098886666666), never the NRHP point [-72.71993343899999, 44.38103805800006].
Footprint problem: none major.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.8m, tower/fleche to 14.6m; Overture height 5.2m excludes tower.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Two-tier tower corrected to documented wooden white with octagonal fleche and finial; gable fan with 1833 date plaque, shuttered relieving-arch front windows and regular tall four-bay side windows added; brick church massing/roof preserved. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 209541, sha256 de8946f438d9a1797aa9a58db0f8c8eae0bbc7edcccf54a51e9743bd15dead21.
