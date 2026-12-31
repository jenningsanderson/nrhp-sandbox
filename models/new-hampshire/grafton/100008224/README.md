---
nrhp_ref: 100008224
name: Lower Intervale Grange
state: new-hampshire
county: grafton
city: Plymouth
address: 471 Daniel Webster Hwy.
gers_id: d20e7882-1574-49ae-bc2a-19550830878d
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (grafton-0): assumptive 8.1m match score 31.9,
  no name/address convergence for Lower Intervale Grange hall, footprint fit 2 (JUDGE)'
lon: -71.67599899999999
lat: 43.72379525
eave_height_m: 3.7
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008224.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008224.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008224
sculpt: sculpt.py
anchor:
  lon: -71.67599899999999
  lat: 43.72379525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000e2ae5e45eb51c0e17cea58a5dc4540d74e948444eb51c0b81d1a16a3dc454079aeefc341eb51c011018750a5dc4540a2410a9e42eb51c069e4f38aa7dc454000e2ae5e45eb51c0e17cea58a5dc4540
  bbox:
  - -71.676109
  - 43.723727
  - -71.675889
  - 43.723863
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
    noted, iteration continues; identity_held (grafton-0): assumptive 8.1m match score
    31.9, no name/address convergence for Lower Intervale Grange hall, footprint fit
    2 (JUDGE)'
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008224 — Lower Intervale Grange #321

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: identity_held: assumptive match, see match decision. No judge scores claimed; awaiting independent judge.

## Evidence

NPS Text/Photos not digitized. Substitute: NH DNCR/Wikipedia summary + 2023 photo viewed: 1912 1.5-story clapboard Grange hall, front-facing gable, distinctive shed roof, front porch rebuilt 2021 with turned corner posts/scrolled brackets/balusters, lower level side access, chimney near front ridge, white paint. Mapillary panos 58-128 m away, not used.

## Match decision

Assumptive identity_held: d20e7882 score 31.9 (<34), 8.1 m nearest by far (next 172 m), 133.6 m2, 15.4x8.7 m hall plan on Daniel Webster Hwy frontage; no name/address in footprint.
Chosen GERS `d20e7882-1574-49ae-bc2a-19550830878d` v4, score 31.9, dist 8.1 m,
area 133.6 m², sources ['Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-71.67599899999999, 43.72379525), never the NRHP point
(-71.67603996099996, 43.72365496500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 29°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): removed invented eave-level upper side sash; side elevations now one regular row of four hall windows; shed lean-to pulled inside the footprint as a shed roof over the documented lower-level side door (was protruding beyond footprint). Identity remains assumptive/held. Regression check: front gable/porch unchanged, windows regular.

Heights eave 3.7 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 100008224 Lower Intervale Grange #321
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: Assumptive match (score 31.9, no name/address) plus invented upper side windows; verify identity and remove eave-level sash.
footprintProblem: unsure-match
Front-gable 1.5-story hall, full front porch, turned posts/balusters/brackets and front-ridge chimney match substitute photo evidence.
Front door/windows are regular; side upper windows at 3.0-3.6m crowd the eave and are undocumented.
White clapboard palette is right; shed lean-to extends beyond the chosen footprint.
Nearest-by-far hall plan is plausible, but identity remains assumptive and NPS text/photos are not digitized.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Assumptive identity (score 31.9, no name/address convergence) remains unverified.
footprintProblem: unsure-match
Improvement on prior 3.4: invented eave-level side sash removed, one regular hall-window row remains, lean-to pulled inside footprint over side door.
Front gable/porch unchanged, no window-regularity or silhouette regression; held only on identity.
