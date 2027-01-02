---
nrhp_ref: '77000110'
name: Ocracoke Light Station
state: north-carolina
county: hyde
city: Ocracoke
address: SR 1326
gers_id: 7630558d-676d-495f-b326-8d8e8c845a42
overture_version: 2
status: finished
held_reason: null
lon: -75.98603325789475
lat: 35.108978326315786
eave_height_m: 19.8
total_height_m: 23.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000110
sculpt: sculpt.py
anchor:
  lon: -75.98603325789475
  lat: 35.108978326315786
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001400000099c40f841aff52c00630c099f38d414016702aad1aff52c0ad889ae8f38d4140ab741ce41aff52c0b9ee9c1cf48d41407b359b221bff52c08365112ff48d41404bf619611bff52c04eae731df48d4140aa5a77981bff52c0d70748eaf38d4140f265fdc11bff52c0c56e449cf38d4140a49aa3d81bff52c0549ff53af38d4140c2f869dc1bff52c04e3ee2fcf28d414010dbccd71bff52c048ddcebef28d4140332779bf1bff52c0018d2d5ff28d4140575c1c951bff52c084b30012f28d41406338e85c1bff52c0cc4b59e1f18d4140c817fe1d1bff52c055d33fd2f18d4140c3b6eadf1aff52c0de8838e7f18d4140f81164a91aff52c0136ee81cf28d4140db858b811aff52c07805476ef28d41401c30fe6c1aff52c07e946cd0f28d4140b1efd46d1aff52c095607138f38d414099c40f841aff52c00630c099f38d4140
  bbox:
  - -75.9860755
  - 35.1089423
  - -75.9859879
  - 35.1090144
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: 74979849-9390-4a43-953b-70648e84b267 F1
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000110 — Ocracoke Light Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round awaiting re-judge).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1823 Ocracoke Light Station: conical whitewashed brick tower, 69ft to focal plane / 75ft above sea level, 5ft walls at base tapering, west doorway, four 2x3 sash windows (2 north, 2 south at base/half height), iron gallery with double railing, circular lens room with 12 trapezoidal panes, cast-iron dome/finial. REAL NPS Text+Photos PDFs read/viewed (photo: tower + keepers quarters from south, 1976). Keepers quarters/oil house are separate footprints, not modelled - one-of-several.

## Match decision

Chosen GERS `7630558d-676d-495f-b326-8d8e8c845a42` v2. score 54.4, dist 3.9m, area 49.7m2 named Ocracoke Lighthouse, margin 21.8; matched footprint is tower only (8m diameter), keeper context flagged not sculpted.
Anchor = footprint ring vertex-mean (-75.98603325789475, 35.108978326315786), never the NRHP point [-75.98607598499996, 35.108917431000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.9x8.0 m frame (u at -60.7 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.
5. Fix round (stage-5, judge largest discrepancy, vs NPS photos): three stepped shaft cylinders replaced by one smooth conical frustum (7.7 m base to 3.7 m at gallery); lantern reduced and rebuilt as tapered lens room with 12 mullion-divided trapezoidal panes between sill/head rings; iron gallery double railing added (posts + mid/top rails); brick pediment added over west doorway; four sash windows shrunk and inset on the tapered shaft. Gallery deck/dome/finial/heights retained from stage-3.

Tower shaft to gallery 19.8m (65ft), lantern/dome top 23.5m (~77ft); Overture height 3.61m rejected. Base diameter 7.6m tapering to 3.7m per NPS diameter figures, rooted in 8m footprint. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — hyde/77000110

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2.5/4/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Against the real NPS photos, the smooth conical whitewashed tower is modeled as three stepped cylinders with visible ledges and an oversized solid-black lantern; gallery double railing, brick pediment and 12 trapezoidal lens panes are absent.
footprintProblem: one-of-several

## Critique

Evidence: REAL NPS Text and Photos in cache-ncF were read/viewed by this judge, including 1976 south views of tower and keepers' quarters and close-up with oil house. Text: 69 ft to focal plane, conical tapering brick tower, west doorway, four 2x3 sash windows (two north, two south), iron gallery with double railing, circular lens room with 12 trapezoidal panes, cast-iron dome/finial. Model gets white shaft, west door, four window positions, gallery deck, dark dome/finial and tower-only named footprint (54.4, 3.9 m, 49.7 m2), but windows are tall protruding dark boxes rather than small inset sash, shaft taper is stepped and too cylindrical at top, lantern diameter is excessive, and keepers' quarters/oil house in the station/photo are omitted as separate footprints.

## Regression and detail check

Regression/detail: stage-1 stepped shaft was already the core defect; later windows/gallery/lantern improve identity without window irregularity. Detail pass: finial is correctly a small lantern finial, not a statue/spire, but railing, lens panes, pediment and smooth cone silhouette fail the photo comparison.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence: real NPS text+photos per README/prior judge (cache-ncF was not present in the local tree at re-judge time, so photo comparison rests on the README/prior-JUDGE photo description, not a fresh viewing). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3.5/4/4/3.5 = 3.80
Verdict: PASS
Largest discrepancy: Keepers' quarters/oil house of the light station remain unmodelled (separate footprints), and the lens-room glazing is a dark tapered frustum with mullions rather than true trapezoidal glass panes; sash windows are still simple inset boxes.
footprintProblem: one-of-several

Critique: Stage-3 largest discrepancy is fixed: three stepped cylinders replaced by one smooth conical frustum (7.7 m base to 3.7 m at gallery) matching the whitewashed tapering tower, lantern reduced with 12 mullion-divided panes between sill/head rings, iron gallery double railing (posts plus mid/top rails) added, brick pediment over the west doorway, and the four 2x3 sash windows (2 north, 2 south) shrunk/inset on the shaft. White shaft, dark dome/finial and tower-only named footprint (score 54.4, 3.9 m, 49.7 m2) retained.
Regression vs stage-3: clear improvement, no regression — gallery deck/dome/finial/heights retained, stepped ledges and oversized solid lantern gone; finial correctly a small lantern finial, not a spire/statue.
