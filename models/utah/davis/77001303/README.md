---
nrhp_ref: 77001303
name: Richards House
state: utah
county: davis
city: Farmington
address: 386 N. 100 East
gers_id: bec5cb5f-7517-4d46-a591-3bb89e38733c
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
identity_held: true
lon: -111.88498725
lat: 40.986690233333334
eave_height_m: 3.5
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001303
anchor:
  lon: -111.88498725
  lat: 40.986690233333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003670ac30a2f85bc0459671f8497e4440ef92382ba2f85bc0790d558c4e7e44408e0b62fba4f85bc0b4c9e1934e7e4440ac6928ffa4f85bc0e0cac80f4b7e4440834cd7b8a3f85bc08ccc6d0c4b7e4440e26b19baa3f85bc02d54a3fc497e44403670ac30a2f85bc0459671f8497e4440
  bbox:
  - -111.8850706
  - 40.9866324
  - -111.884898
  - 40.986773
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77001303 — Richards House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

c.1860 1-story 3-room stone T-plan, multicolored random-rubble igneous stone, plain cornice/frieze, flat wood lintels/sills, square bays, 6/6 sash; front porch hipped canopy full length of west side of T trunk on round wood columns+brackets (post-1890); 1-story frame hipped wing east+south of trunk (post-1890). Facade west. Photos p.1 viewed (west front, stone + porch).

## Match decision

Nearest candidate score 22.0, 18.0 m, 199 m2 west of NRHP point with T-like notched outline converging with plan; east candidate (236 m2) rejected as plainer rectangle across 100 E. Below 34, identity_held. Chosen GERS bec5cb5f-7517-4d46-a591-3bb89e38733c, score 22.0, dist 18.0 m,
area 199.3 m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-111.88498725, 40.986690233333334), never the NRHP
point [-111.88473610299997, 40.98668932800007]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: stone wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.5 m, total 5.9 m. Eave 3.5/ridge 5.8 m, 1-story photo proportions.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001303.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001303.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001303


- Overture 2026-12-16.0 footprint bec5cb5f-7517-4d46-a591-3bb89e38733c (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

reduced roof bulk on stone T-plan and frame wing; frame wing differentiated with siding courses; round porch columns added under full-length canopy. Identity below threshold remains held.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 77001303 Richards House

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity below threshold (22.0, 18 m) and brown roofs are oversized over stone T-plan and hipped frame wing.
footprintProblem: unsure-match
Fix instructions: Verify west T-trace identity vs east candidate; reduce roof bulk, differentiate stone trunk vs frame wing, keep full-length porch canopy on round columns.
Regression check: Windows regular; no floating features; porch canopy open; silhouette roof-heavy; wing overlaps trunk.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: identity below threshold (22.0, 18 m) and brown roofs remain oversized over stone T-plan/frame wing.
footprintProblem: unsure-match
Regression check: full-length porch canopy on round columns present, siding courses on frame wing, windows regular.
Justification: Roof/porch tweaks help, but stone-vs-frame differentiation is weak and identity unproven.
