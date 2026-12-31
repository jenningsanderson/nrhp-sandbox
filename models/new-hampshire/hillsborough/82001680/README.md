---
nrhp_ref: 82001680
name: Barnes, Jonathan, House
state: new-hampshire
county: hillsborough
city: Hillsborough Center
address: North Rd.
gers_id: b537ded7-a0df-413b-9f86-11335292adb0
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-3): assumptive fragment footprint
  (main house only, score 32.6 dist 7.4m); east kitchen/chamber and shop additions
  modelled at invented scale wholly outside GERS footprint, footprint fit 2 (JUDGE
  stage-5 re-judge)'
lon: -71.93329175
lat: 43.147769249999996
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001680
sculpt: sculpt.py
anchor:
  lon: -71.93329175
  lat: 43.147769249999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009b728577b9fb51c0997e8978eb9245406a865451bcfb51c04033880fec924540a59e05a1bcfb51c03cdee4b7e8924540bf4868cbb9fb51c065a54929e89245409b728577b9fb51c0997e8978eb924540
  bbox:
  - -71.933388
  - 43.14771
  - -71.933195
  - 43.147829
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-3): assumptive fragment
    footprint (main house only, score 32.6 dist 7.4m); east kitchen/chamber and shop
    additions modelled at invented scale wholly outside GERS footprint, footprint
    fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001680 — Barnes, Jonathan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no model).
Status held: judge 4/4/3/4/2 = 3.4 HELD, fragment footprint; stage-5 fix applied, awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

2.5-story gable frame double house, five-bay south facade 9/6 sash original clapboard, central doorway transom Tuscan pilasters entablature triangular pediment, smaller 6/6 hall window above, full classical cornice crown/bed returns, fieldstone foundation, two brick chimneys, west elevation to North Road three windows/floor (middle smaller) + attic, rear irregular six-bay first/three-bay second; east additions (kitchen/chamber + one-story shop) not in chosen footprint, flagged. Photo1 south+west, photo2 rear/ell/shed.

## Match decision

assumptive: score32.6 dist7.4 area160 rectangular 14.3x11.4 five-bay main-house footprint nearest <=25m; REJECT 61551fda SW irregular 241m2 across/away from North Rd frontage as barn/neighbour; identity_held=true, east additions absent from footprint. Chosen GERS `b537ded7-a0df-413b-9f86-11335292adb0` v4, score 32.6,
dist 7.4 m, area 159.7 m². Anchor = footprint ring vertex-mean
(-71.93329175, 43.147769249999996), never the NRHP point [-71.93345240499997, 43.14767969400003].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at -7.4°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/columns/balustrade, tower/
   dormer/steps as documented; lettering not modelled.
5. Fix round (stage-5, judge largest discrepancy): Missing east additions modelled at nomination scale east of main house — kitchen/chamber ell plus one-story shop, both gabled — explicitly outside the fragment GERS footprint and flagged as such; invented finished east elevation windows removed (east wall now party wall); doorway columns replaced with flat Tuscan pilasters; shutters and classical cornice returns added. Match remains assumptive/identity_held.

Heights eave 6.8 m / total 9.8 m from nomination form and
photo proportion. Unseen elevations follow documented rhythm; gaps flagged in
match decision. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82001680 Barnes, Jonathan, House
Judge agent: ed95268d-a095-4f70-9066-055bf6d286cd
Final scores: 4/4/3/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Verify the assumptive main-house footprint and model/flag the missing east kitchen/chamber and shop additions rather than inventing a finished east elevation.
footprintProblem: fragment

2.5-story five-bay south facade, smaller hall window, pedimented central doorway, west three-windows-per-floor with smaller middle, rear six/three-bay rhythm, two brick chimneys and white clapboard match photo/Section 7.
Tuscan pilasters become columns, shutters and classical cornice returns are absent, and east windows are invented where additions should attach.
Footprint is only the rectangular main house at 7.4 m with identity_held and east additions absent—a fragment of the nominated complex, so footprint fit is 2 despite a good main block.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: East kitchen/chamber and shop additions are modelled at invented scale wholly outside the fragment GERS footprint; assumptive match identity remains unverified.
footprintProblem: fragment
Flat Tuscan pilasters replace columns, shutters and classical cornice returns added, and invented finished east-elevation windows removed — main block now matches photo/Section 7 well.
Modelling the missing additions improves completeness but cannot raise footprint fit: the footprint is still only the main house.
Improvement vs prior 3.40 and mean above bar, but HELD on footprint fit 2.
