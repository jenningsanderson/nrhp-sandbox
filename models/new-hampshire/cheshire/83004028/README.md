---
nrhp_ref: 83004028
name: Gowing, James, Farm
state: new-hampshire
county: cheshire
city: Dublin
address: Page Rd.
gers_id: 6f7a9497-8b49-41f4-a371-c49922b21beb
overture_version: 4
status: held
lon: -72.0365721
lat: 42.878005817
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004028
sculpt: sculpt.py
anchor:
  lon: -72.0365721
  lat: 42.878005817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003f1efaee560252c09be040ed5c704540515bd9f4560252c0b24ae9995e7045407bb5487f540252c07cc15dac5e704540524da48f540252c0df180280637045409fe74f1b550252c08c1aa77c637045409ffe582d550252c02ab80ec4687045408c5c8132570252c0b33ff5b4687045400fdf782d570252c0e9fcca396770454044094499570252c096fe6f36677045409e0c8e92570252c014f8794265704540aa752c00570252c0fcb5ab4665704540ced8e1f9560252c0f72cbe576370454008d1b58a590252c02cb6494563704540e456f77e590252c058b730c15f7045406e9ffaac570252c010f1c5cd5f7045407ac0e1aa570252c00b067c235f704540d8d9eb38590252c0e78bbd175f7045409d1d5f31590252c08fa850dd5c7045403f1efaee560252c09be040ed5c704540
  bbox:
  - -72.0367152
  - 42.877834
  - -72.0364073
  - 42.8781972
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004028 — Gowing, James, Farm

Bespoke sculpt.py, no arguments, writes candidate.gltf. Rounds stage-1/2/3/5 in rounds/. Status held, awaiting independent judge; no scores claimed. Mapillary not used — NPS text+photos sufficient.

## Evidence (Section 7/18 read; Photos PDF viewed)
Original 1.5-storey late-18c Cape forms south side of roughly U-shaped Colonial Revival complex (1938 reconstruction/additions), varied rooflines, clapboard/shingle, 2 large bow windows, mostly 9/6 windows, stonewalls S/E. Photo (from road looking west): dark walls, white trim, steep gables, bow window, gabled entry, chimney.

## Match decision
Confident: top GERS score 34.6, dist 5.4 m, area 621 m2, stepped U-complex footprint fits Sec.18. REJECTED 549733d9-5fff-4f32-af20-1ad201afa928 (32.1, 7.9 m, 257.2 m2, north) as later school/farm building north of historic complex; adfa0634 31.6 m rejected. Anchor = footprint ring vertex-mean (-72.036572100, 42.878005817), never NRHP point [-72.03653579399997, 42.878245019000076].

## Model / stages / heights
1 massing: south Cape bar + west/east/north wings, varied gable ridges inside footprint. 2 openings: regular 9/6-type sash, 2 bow windows, doors. 3 refinement: white trim bands, gabled entry vestibule, 3 chimneys, stone-base band, steps. Dark shingle/clapboard palette from photo. Heights eave 4.6 m / total 7.4 m from storey count + photo proportion. Unseen elevations follow documented rhythm (inference).

5. Stage-5 fix (judge 3.20): perimeter bars around open U courtyard (was solid-filled), varied eave/ridge heights + courtyard cross-gable, two curved arc-facet bow windows replacing flat boxes, chimneys/stone base no longer white accent, courtyard-face windows. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004028 Gowing, James, Farm
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/3/3/4/3 = 3.20
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Open/read the U-shaped courtyard and varied rooflines, and make the two bow windows project as curved bays rather than flat boxes.
footprintProblem: complex
Inventory/photo: original 1.5-storey Cape on south of roughly U-shaped Colonial Revival complex, varied rooflines, clapboard/shingle, two large bow windows, mostly 9/6 sash, dark walls/white trim, gabled entry and chimney. Model assembles four gabled bars, bow boxes, entry vestibule and chimneys in dark/white palette. Courtyard and roofline variety are simplified into regular bars, windows are uniformly regular, and white accent chimneys are wrong. Confident stepped complex footprint, but complex fit only 3.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Reconnect perimeter bars — SE and west gaps fragment the U complex into detached blocks.
footprintProblem: complex
Open U courtyard, varied eave/ridge heights, courtyard cross-gable and two curved arc-facet bow windows address prior critique; courtyard/outer 9/6 rhythm regular. Regression: bars are now disconnected at SE and west junctions, so complex reads fragmented versus stage-3 connected massing, and roof-mat chimneys are not brick. Mean unchanged from prior 3.20.
