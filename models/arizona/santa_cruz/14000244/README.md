---
nrhp_ref: '14000244'
name: U.S. Inspection Office, Morley Gate-Nogales, Arizona
state: arizona
county: santa_cruz
city: Nogales
address: International St. at Morley Ave.
gers_id: 3afb20eb-3f2b-415c-aee2-1e654a8bce86
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.94259618
lat: 31.3324834
eave_height_m: 3.4
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000244
sculpt: sculpt.py
anchor:
  lon: -110.94259618
  lat: 31.3324834
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000006d3d5c251bc5bc0807f4a9528553f407b0b355456bc5bc01a749da113553f4028f96c7855bc5bc0e56613bb11553f40061e296c50bc5bc0807f4a9528553f4006d3d5c251bc5bc0807f4a9528553f40
  bbox:
  - -110.9427691
  - 31.3323018
  - -110.9424086
  - 31.3326505
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000244 — U.S. Inspection Office, Morley Gate-Nogales, Arizona

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

NPS Text PDF Section 7 + photos pp.21-27 viewed (Photos PDF not digitized, 1965-byte placeholder). 1930 Spanish Revival 1-story stucco inspection kiosk, low-pitched hipped Spanish-tile roof, wide eaves, chamfered west front with band of three 1/1 windows facing flat-roofed one-lane porte-cochere of equal floor area on two stucco columns with ogee crowns, arched north entry + arched check-in window, east pair of round-header 1/1 windows, wrap-around concrete stairs, flagpole. Custom House in bound second form is a separate resource; this ref is the Morley Gate kiosk only.

## Match decision

Chosen GERS `3afb20eb-3f2b-415c-aee2-1e654a8bce86` v1, score 48.0, dist 22.0 m,
area 280.3 m², sources OpenStreetMap. identity_held reassignment: nearest 92225f73 (1222m2, score57.5) and 1676195c (710m2) explicitly rejected as the non-contributing port Main/Head buildings, far larger than the documented kiosk; chosen 3afb20eb score48.0 dist22.0m area280.3m2 is the long narrow kiosk+porte-cochere roof strip along International St. Kiosk block modelled at its east end, porte-cochere canopy west (footprint strip longer than documented canopy, not fully modelled); openings on kiosk walls only.
Anchor = footprint ring vertex-mean (-110.94259618, 31.33248340), never the NRHP point
(-110.94234772699997, 31.332390531666725).

## Model / stages / palette / heights

1. Massing: kiosk block at east end of roof strip + long flat porte-cochere canopy west on columns.
2. Openings/features: three-window band on chamfered west kiosk wall, arched north entry/check-in, round-header east pair.
3. Refinement: hipped tile roof, canopy slab/columns, stairs, flagpole.
5. Fix round (stage-5): chamfered west kiosk front rebuilt as chamfered prism plan with the three-window band on the chamfer face; porte-cochere shortened to equal-area one-lane canopy (7.3–15 m) on two columns with ogee crowns; wrap-around stair tiers added north/east. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[15,22] v[-3.1,3.1] m, u at 52.8°),
not on the full footprint bounding box. Heights eave 3.4 m / total 4.6 m:
Eave 3.4m/total 4.6m from photo proportion of 1-story kiosk; no Overture height. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 14000244 (independent, az2-0 Santa Cruz)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: chamfered west kiosk front is modelled as a plain rectangle and the porte-cochere canopy is overlong relative to the documented equal-area one-lane canopy
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-14000244.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Tile hip roof, stucco, three-window band, arched north entry/check-in and round-header east pair are present, but the defining chamfer is absent, canopy columns lack ogee crowns, and wrap-around stairs are only a slab. Identity-reassigned 280.3m2 strip is longer than the modelled kiosk+canopy. Detail check: flagpole present; no statue/spire confusion; window rhythm regular.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: identity-reassigned 280.3m2 kiosk+canopy strip remains longer than the documented equal-area kiosk/porte-cochere and placement within it is assumptive
footprintProblem: complex

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Chamfered west kiosk prism, shortened one-lane canopy on ogee-crowned columns and wrap-around stair tiers now read in the stage-5 render vs stage-3; tile hip, stucco, three-window band, arched entry and flagpole retained. Canopy still dominates the kiosk visually and the strip footprint is not fully explained.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
