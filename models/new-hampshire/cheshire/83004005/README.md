---
nrhp_ref: 83004005
name: Allison, Capt. Samuel, House
state: new-hampshire
county: cheshire
city: Dublin
address: Keene Rd.
gers_id: 844afad6-0b13-47e0-a861-c0a62d0b0cef
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-3): Chosen 844afad6 v4 score33.1 dist6.9
  area60.4: 8.4x7.4m main-house rectangle SW of NRHP point, facade SW toward Keene
  Rd/reservoir. REJECTED ec5bdde6 similar rectangle immediately north as rear ell/garage
  fragment (perpendicular axis), and 13560dcc 149.5m2 SW... footprint fit 2 (JUDGE,
  mean 3.20 HELD)'
lon: -72.118855
lat: 42.91272425
eave_height_m: 5.5
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004005
sculpt: sculpt.py
anchor:
  lon: -72.118855
  lat: 42.91272425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c90391459a0752c0766eda8cd3744540519fe40e9b0752c0fed5e3bed5744540e0f76f5e9c0752c0c3d7d7bad4744540575c1c959b0752c00bec3191d2744540c90391459a0752c0766eda8cd3744540
  bbox:
  - -72.118919
  - 42.912676
  - -72.118791
  - 42.912773
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-3): Chosen 844afad6 v4 score33.1
    dist6.9 area60.4: 8.4x7.4m main-house rectangle SW of NRHP point, facade SW toward
    Keene Rd/reservoir. REJECTED ec5bdde6 similar rectangle immediately north as rear
    ell/garage fragment (perpendicular axis), and 13560dcc 149.5m2 SW... footprint
    fit 2 (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004005 — Allison, Capt. Samuel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate).
Status held: awaiting independent judge; assumptive, identity_held (nearest fragment, main house only). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7/inventory description read; Photos PDF viewed)

Inventory description + side-view photo facing west viewed: c.1825-30 two-story frame Federal house, five-bay facade, central doorway elliptical fanlight/sidelights, 6/6 windows, later full-length front porch, single-story rear ell, asbestos siding over clapboards, overlooking Howe Reservoir; 3-stall garage and horse shed separate.

## Match decision

Chosen 844afad6 v4 score33.1 dist6.9 area60.4: 8.4x7.4m main-house rectangle SW of NRHP point, facade SW toward Keene Rd/reservoir. REJECTED ec5bdde6 similar rectangle immediately north as rear ell/garage fragment (perpendicular axis), and 13560dcc 149.5m2 SW at 27.4m as barn/garage-scale. Assumptive, identity_held; ell/garage not in footprint, not modelled.
Chosen GERS `844afad6-0b13-47e0-a861-c0a62d0b0cef` v4, score 33.1, dist 6.9 m,
area 60.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.118855, 42.91272425), never the NRHP point
(-72.11873307699994, 42.91275983500003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 118.0°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters, chimneys, porch/steps/rails as
   documented; lettering not modelled.
5. Stage-5 fix (judge 3/4/3/3/2, HELD, fragment footprint): documented single-storey rear ell modelled (gabled, regular sash rear+sides, rear door, chimney), extending beyond the 60.4m2 main-house fragment toward the rejected northern rectangle — footprint identity still unverified/noted; door sidelights added beside elliptical fanlight.

Heights eave 5.5 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004005 Allison, Capt. Samuel, House
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/4/3/3/2 = 3.00
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Model the single-storey rear ell (and verify main-house footprint) instead of shipping the main block alone.
footprintProblem: fragment
Inventory/photo: two-storey frame Federal house, five-bay facade, central elliptical-fanlight door, 6/6 sash, full-length front porch and single-storey rear ell. Model captures five bays, fanlight, porch columns/roof and regular sash. The rear ell is omitted and the chosen 60.4m2 footprint is only a main-house fragment, with a similar northern rectangle rejected as ell/garage. White clapboard/asbestos palette is generic. Assumptive identity plus fragment footprint keep it below the bar.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Verify main-house/ell footprint: modelled ell extends beyond the 60.4 m2 fragment toward the rejected northern rectangle, identity unverified.
footprintProblem: fragment
Documented single-storey rear ell (gabled, regular sash, rear door, chimney) and door sidelights beside the elliptical fanlight fix the stage-3 omissions with no regularity regression.
Improvement from prior 3.00, but fragment footprint fit 2 keeps it HELD.
