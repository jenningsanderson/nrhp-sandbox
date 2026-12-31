---
nrhp_ref: 83004082
name: Strongman, Henry, House
state: new-hampshire
county: cheshire
city: Dublin
address: Peterborough Rd.
gers_id: f679acae-0492-43fc-993d-aed0ccf9224d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held/merged:
  nearest f679acae 321.9m2 dist28.9m score11.1, next 130m rejected; 32.3x10.1m rectangle
  is far longer than cape alone - read as merged house+ell(+barn line), house+ell
  modelled in NW 22m of outline, SE remainder left empty,... footprint fit 2 (JUDGE,
  mean 3.4 HELD)'
lon: -72.0310904
lat: 42.9049255
eave_height_m: 3.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004082
sculpt: sculpt.py
anchor:
  lon: -72.0310904
  lat: 42.9049255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000036a6cc72fe0152c0f049cc58d97345406552431b000252c0cda7339cd7734540af55cc52fc0152c0a8469edacf73454080a955aafa0152c036296096d173454036a6cc72fe0152c0f049cc58d9734540
  bbox:
  - -72.0312565
  - 42.9047807
  - -72.0309244
  - 42.9050704
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held/merged:
    nearest f679acae 321.9m2 dist28.9m score11.1, next 130m rejected; 32.3x10.1m rectangle
    is far longer than cape alone - read as merged house+ell(+barn line), house+ell
    modelled in NW 22m of outline, SE remainder left empty,... footprint fit 2 (JUDGE,
    mean 3.4 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004082 — Strongman, Henry, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

Henry Strongman House c.1770s: simple white clapboard Cape Cod type, central chimney, asymmetric facade, small late-1700s openings (2/2 sash replacing small panes), taller proportions than usual Cape; long boarded ell-shed attached behind, gable lower than house; 1-1/2-story barn-carriage shed NE with vertical boarding not modelled as attached. Photo: long cape facade, door left-of-centre, central brick chimney, gable end right with attic window.

## Match decision

ASSUMPTIVE identity_held/merged: nearest f679acae 321.9m2 dist28.9m score11.1, next 130m rejected; 32.3x10.1m rectangle is far longer than cape alone - read as merged house+ell(+barn line), house+ell modelled in NW 22m of outline, SE remainder left empty, placement within outline unverified. 25-50m band: isolation + Peterborough Rd frontage.
Chosen GERS `f679acae-0492-43fc-993d-aed0ccf9224d` v4, score 11.1, dist 28.9 m,
area 321.9 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0310904, 42.9049255), never the NRHP point
(-72.03131977599998, 42.90530282900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -54.2°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 3.9 m / total 6.9 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Ell-shed moved behind the Cape (+v, boarded trim, rear windows, east door) instead of inline extension; Cape shifted to front of merged outline, east gable attic window freed. Merged-outline placement remains unverified and SE remainder remains empty — footprint/identity not fixable in geometry alone. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004082 Strongman, Henry, House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Merged 32 m outline is only partly occupied and ell is placed inline; verify placement and model ell behind the Cape as documented.
footprintProblem: merged
Long white Cape, asymmetric facade door/windows, central brick chimney and gable attic window match the photo's tall proportions.
Footprint is far longer than the Cape and the model leaves the southeast remainder empty, with placement inside the outline unverified.
Ell-shed behind the house is rendered as an inline extension, changing the plan reading; attic window sits on the junction wall.
Materials and regular small openings are convincing; no invented dormers or ornament.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Merged 32 m outline remains only partly occupied with SE remainder empty and placement unverified; verify placement/identity before any geometry change.
footprintProblem: merged
Ell-shed moved behind the Cape as documented, east gable attic window freed, asymmetric facade and central chimney retained; no regularity/silhouette regression vs stage 3. Improvement vs prior mean 3.2, but footprint fit 2 (merged, partly empty outline) keeps it below the pass bar regardless of mean.
