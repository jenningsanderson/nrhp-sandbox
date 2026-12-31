---
nrhp_ref: 83004007
name: Appleton--Hannaford House
state: new-hampshire
county: cheshire
city: Dublin
address: Hancock Rd.
gers_id: 3d8f02f5-38b5-4936-b78a-7e3d2308c83a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-3): Chosen 3d8f02f5 v4 score20.6 dist19.4
  area94.1: 9.0x10.6m four-square rectangle east/nearest road. REJECTED 486b3032 near-identical
  rectangle SW at 35.7m as adjoining farm/neighbour house. Assumptive <=25m, identity_held;
  shed-ell outside footprint omitted,... footprint fit 2 (JUDGE, mean 3.40 HELD)'
lon: -72.00627589999999
lat: 42.9104978
eave_height_m: 5.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004007
sculpt: sculpt.py
anchor:
  lon: -72.00627589999999
  lat: 42.9104978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b9196ec0670052c0668f06a689744540c0df79f3650052c0c6973f9589744540a886a2e5650052c011853bbc8c744540a1c096b2670052c0b27c02cd8c744540b9196ec0670052c0668f06a689744540
  bbox:
  - -72.0063325
  - 42.9104487
  - -72.0062193
  - 42.9105469
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-3): Chosen 3d8f02f5 v4 score20.6
    dist19.4 area94.1: 9.0x10.6m four-square rectangle east/nearest road. REJECTED
    486b3032 near-identical rectangle SW at 35.7m as adjoining farm/neighbour house.
    Assumptive <=25m, identity_held; shed-ell outside footprint omitted,... footprint
    fit 2 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004007 — Appleton--Hannaford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; assumptive, identity_held (nearest, 19.4m, house-form). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Inventory description + front-view photo facing northwest viewed: c.1785 Late Georgian frame four-square, large central chimney, five-bay facade, corniced projecting window frames 12/12 below and 12/8 second story, central doorway Tuscan pilasters/full entablature/triangular pediment, original clapboarding, small single-story porch NE and low gabled shed-ell set back NE, faces southeast toward Hancock Rd a few yards away.

## Match decision

Chosen 3d8f02f5 v4 score20.6 dist19.4 area94.1: 9.0x10.6m four-square rectangle east/nearest road. REJECTED 486b3032 near-identical rectangle SW at 35.7m as adjoining farm/neighbour house. Assumptive <=25m, identity_held; shed-ell outside footprint omitted, NE porch inset in footprint strip.
Chosen GERS `3d8f02f5-38b5-4936-b78a-7e3d2308c83a` v4, score 20.6, dist 19.4 m,
area 94.1 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.00627589999999, 42.9104978), never the NRHP point
(-72.00657281399998, 42.91046584400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.

Heights eave 5.8 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.40, FP2): main block restored to true four-square 9.0x10.6m filling footprint (porch strip removed), low gabled shed-ell + small NE porch added at rear-east outside footprint as documented, regular 5-bay rhythm, brick central chimney. Identity vs near-identical SW neighbour remains assumptive/held - not verifiable in geometry. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004007 Appleton--Hannaford House
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/4/4/4/2 = 3.40
Final scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Verify identity against the near-identical SW house and restore a true four-square width/shed-ell rather than squeezing the house beside a porch strip.
footprintProblem: unsure-match
Inventory/photo: c.1785 Late Georgian four-square, large central chimney, five-bay facade, 12/12 below/12/8 above, Tuscan-pilaster pedimented door, NE porch and low shed-ell. Model has the chimney, bay rhythm, door entablature/pediment and porch. Main block is only 7.4m wide by 10.6m deep because the footprint strip is allocated to porch, so four-square proportions are squeezed and shed-ell is omitted. Clapboard palette is right. Assumptive 19.4m match with near-identical rejected neighbour makes footprint/identity 2.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity vs near-identical SW neighbour still unverified; recolour dark slate accent chimney to brick.
footprintProblem: unsure-match
Stage 5 restores true 9.0x10.6m four-square, regular five-bay 12/12+12/8 rhythm, pedimented door, NE porch and low shed-ell — massing defect fixed. No window/silhouette regression, but chimney changed to dark accent despite 'brick' claim. Mean unchanged from prior 3.40 because footprint/identity remains 2; held on identity, not geometry.
