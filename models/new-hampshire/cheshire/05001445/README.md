---
nrhp_ref: 1311525
name: Bradley, Stephen Rowe, House
state: new-hampshire
county: cheshire
city: Walpole
address: 43 Westminster St.
gers_id: e2335970-2c39-4587-93f8-c99cacb9636b
overture_version: 4
status: held
lon: -72.42986866666666
lat: 43.079599308333336
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001445
sculpt: sculpt.py
anchor:
  lon: -72.42986866666666
  lat: 43.079599308333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a04db3e5811b52c005cf73fa308a45405e190a8e811b52c07c197be5308a45409a4b6029811b52c0685a6265348a4540d485b3b6841b52c091ed7c3f358a4540eb68c130851b52c0824c7cff308a4540f833bc59831b52c005453d8e308a4540cfe2207c831b52c08e5c925e2f8a4540dabb500a841b52c0d04b20802f8a454075dc3a49841b52c007239b502d8a454023febc04821b52c084e85ac52c8a4540709b04ca811b52c08fa449ce2e8a4540b2cfad21821b52c0185a42e32e8a4540a04db3e5811b52c005cf73fa308a4540
  bbox:
  - -72.4300043
  - 43.0794913
  - -72.4297584
  - 43.07975
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-0): Chosen nearest e2335970 score31.1
  dist8.9m area364m2 (main+ell+veranda merged, bbox20x29m); 214m2 candidate south
  is the English barn behind house, rejected. identity_held per <34 rule though convergence
  strong. Identity: assumptive identity_held (nearest... footprint fit 3 (JUDGE, mean
  3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-0): Chosen nearest e2335970
    score31.1 dist8.9m area364m2 (main+ell+veranda merged, bbox20x29m); 214m2 candidate
    south is the English barn behind house, rejected. identity_held per <34 rule though
    convergence strong. Identity: assumptive identity_held (nearest... footprint fit
    3 (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001445 — Bradley, Stephen Rowe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence (read/seen)

NPS Text Section 7 read + Photos PDF p.1 viewed (portico/Palladian detail): c.1808 Federal 2-story clapboard, nearly square 44x39ft 5x5 bays, broad low slate hip roof 7/12, entries centered each elevation, Doric pilasters segmenting facade, original portico on pairs of Ionic columns, Palladian window above entry, 6/6 sash with shutters, triglyph frieze/deep cornice, large red brick chimneys with black caps piercing side slopes, c.1901 east 1-story extensions, west+south veranda on eight Ionic columns, SE kitchen ell, small south dormer.

## Match decision

Chosen nearest e2335970 score31.1 dist8.9m area364m2 (main+ell+veranda merged, bbox20x29m); 214m2 candidate south is the English barn behind house, rejected. identity_held per <34 rule though convergence strong. Identity: assumptive identity_held (nearest <=25m, barn rejected). Chosen GERS `e2335970-2c39-4587-93f8-c99cacb9636b` v4,
score 31.1, dist 8.9 m, area 363.7 m², sources
Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-72.4298687, 43.0795993), never the NRHP point
(-72.42967843799994, 43.07959050800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis at 0° from east, roof
   forms per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence; unseen
   elevations follow the documented rhythm.
3. Refinement: cornices/bands, chimneys, porch/portico/tower/steps as
   documented; lettering not modelled.

Heights eave 6.8 m / total 9.0 m. Eave 6.8m/total 9.0m from 44x39ft 2-story form, 7/12 hip + photo proportion; no Overture height used.

Stage 5 (fix, = candidate): refit to footprint zones (main north, ell south); SE kitchen ell shrunk to 1-story 3.2m-eave gabled block separated from west+south veranda (veranda stops clear of ell); chimneys moved to pierce hip end slopes with dark caps.

## Judge reviews

# Judge review — 05001445 Bradley, Stephen Rowe, House
Judge agent: separate judge (df83f92b-be6f-4e93-af26-228412b29af8)
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: SE kitchen ell is modelled as a large near-2-story hip-roofed block (4.8m eave) — lower/shrink it and separate it from the west+south veranda.
footprintProblem: merged
Nearly square 44x39ft 5x5-bay main block, low hip roof, centered entries, Palladian window and paired-column portico match Section 7/photos.
Openings are regular on all elevations; pilasters and cornice band are present on the north front only.
Merged footprint (main+ell+veranda, 364m2, score 31.1) is plausible and the barn candidate was rightly rejected, but model v-span underfills the outline.
Chimneys sit on the ridge centerline rather than piercing the side slopes; red/black-cap treatment is only partly captured.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: SE ell overshrunk and detached as a 1-story gable bar — Section 7 describes an attached short 1.5-story gable ell connecting to a 2-story 3x2-bay pyramidal-hip servants' block; rebuild that pair.
footprintProblem: merged
No net improvement vs prior 3.40: chimneys now pierce the hip end slopes with dark caps and the west+south veranda stops clear of the ell, but the ell fix regresses against the documented servants'-block massing.
Main 44x39ft 5x5-bay block, Palladian window, paired-column portico and regular openings remain sound; ell porch and stove chimney are missing.
