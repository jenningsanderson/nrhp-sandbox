---
nrhp_ref: 83004074
name: Robbe, James, Jr., House
state: new-hampshire
county: cheshire
city: Dublin
address: Old Peterborough Rd.
gers_id: 5df267b1-af67-403f-8988-50a19fec0896
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held: nearest
  5df267b1 147.2m2 dist33.9m score6.1, only candidate within 234m; elongated outline
  converges with cape+long ell/greenhouse merged, separate east garage excluded. 25-50m
  band justified by isolation + form convergence, no... footprint fit 3 (JUDGE, mean
  3.2 HELD)'
lon: -71.9997212
lat: 42.8920207
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004074
sculpt: sculpt.py
anchor:
  lon: -71.9997212
  lat: 42.8920207
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a4294c29f9ff51c05aab2cc02d72454039fd8f02faff51c0359bc761307245408b20297dfcff51c024360eab2e724540327c9f05fcff51c02a6f47382d724540730c6da5fcff51c06ca68cc92c72454037ddb243fcff51c08a7db89a2b724540a4294c29f9ff51c05aab2cc02d724540
  bbox:
  - -71.9997953
  - 42.8919557
  - -71.9995826
  - 42.8921015
publishable: false
footprint_problem: unsure-match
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
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held:
    nearest 5df267b1 147.2m2 dist33.9m score6.1, only candidate within 234m; elongated
    outline converges with cape+long ell/greenhouse merged, separate east garage excluded.
    25-50m band justified by isolation + form convergence, no... footprint fit 3 (JUDGE,
    mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004074 — Robbe, James, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

1825 1-1/2-story central-chimney Cape, clapboard 5-bay facade, narrow 9/6 windows, facing southeast, raised grass terrace/rubble retaining wall in front; long ell (once shed, closed in) connects to 1976 board-sided 2-story garage with built-in greenhouse; separate 2-story garage east and gambrel shed not modelled. Photo: cape left with central chimney, lower ell/greenhouse centre-right behind stone wall.

## Match decision

ASSUMPTIVE identity_held: nearest 5df267b1 147.2m2 dist33.9m score6.1, only candidate within 234m; elongated outline converges with cape+long ell/greenhouse merged, separate east garage excluded. 25-50m band justified by isolation + form convergence, no name/address in footprint.
Chosen GERS `5df267b1-af67-403f-8988-50a19fec0896` v4, score 6.1, dist 33.9 m,
area 147.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.9997212, 42.8920207), never the NRHP point
(-71.99976869999995, 42.89164877800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 30.4°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 3.4 m / total 6.0 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Split low ell into low connector + documented 2-story board-sided garage (trim boards, garage door) with three tall regular greenhouse panes and upper windows; terrace/foundation accent changed to stone grey with cap course and rubble joints; Cape windows regular, dark glass. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004074 Robbe, James, Jr., House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Long ell/garage is modelled as a low one-story block; raise/split it into the documented two-story board-sided garage with greenhouse glazing.
footprintProblem: merged
Five-bay Cape massing, central chimney, narrow regular facade windows and terrace wall are present and match the photo's left-hand block.
Identity is assumptive at 33.9 m with score 6.1; the elongated outline plausibly merges Cape plus ell/greenhouse and excludes the separate east garage, but is unverified.
The dark slab retaining wall reads as a black plinth rather than rubblestone, and ell glazing is oversized regular windows.
Regression/detail: window rhythm is regular; no dormer/steeple invention, but chimney cap and terrace material need correction.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Two-story garage now overshoots: its 6.8 m ridge dominates the Cape, whereas the photo shows the ell/greenhouse lower than the Cape; lower garage eave/ridge and make greenhouse glazing a continuous glazed bay, not regular windows.
footprintProblem: merged
Split connector/garage and stone-grey terrace with cap/joints address the prior fix in plan, but silhouette regressed against the photo (garage too tall, board siding indistinguishable from Cape clapboard). Window rhythm stays regular, no invented dormers. No net improvement vs prior mean 3.2; identity remains assumptive/merged.
