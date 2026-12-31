---
nrhp_ref: '85000081'
name: Wright, Harold Bell, Estate
state: arizona
county: pima
city: Tucson
address: 850 N. Barbara Worth
gers_id: e8455a98-0828-4c55-8598-0bc6b73cb7ce
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: reassigned by size/plan convergence, guest house/garage
  excluded'
lon: -110.85427254
lat: 32.23507268
eave_height_m: 4.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000081
sculpt: sculpt.py
anchor:
  lon: -110.85427254
  lat: 32.23507268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bf599423aeb65bc0afe0c84d1e1e404048f88326aeb65bc0169e3cd11a1e40402a3bfda0aeb65bc0ab5d13d21a1e4040dc589aa5aeb65bc031822106151e4040bf599423aeb65bc09cc24a05151e4040b338ad25aeb65bc08b77369a121e40400ed539abaab65bc0bbfbd291121e4040d834a5abaab65bc0f775e09c111e4040f7b2486ea8b65bc0e5380197111e4040fdb73764a8b65bc0f6a633411e1e4040bf599423aeb65bc0afe0c84d1e1e4040
  bbox:
  - -110.8544096
  - 32.2349118
  - -110.8540278
  - 32.2352998
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: reassigned by size/plan convergence,
    guest house/garage excluded'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000081 — Wright, Harold Bell, Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1922 Pueblo Revival estate: large one-story irregular U-shaped main house around central courtyard, rough stucco earthen brown, parapet roofs, south front with carport, west wing, arched patio gate wall, Spanish-tile lean-to porch, iron canales, battered fireplace chimney, timber west porch on log columns; guest house/garage separate, not modelled.

## Match decision

REJECTED nearest 365m2 at 38.1m (guest/garage-scale); chosen 1398.3m2 bbox 36x43m at 39.6m by size/U-plan convergence for large main house; identity_held reassignment, score 0.4. Chosen GERS `e8455a98-0828-4c55-8598-0bc6b73cb7ce` v1, score 0.4, dist 39.6 m,
area 1398.3 m², sources ['OpenStreetMap']. Anchor = footprint ring vertex-mean
(-110.85427254, 32.23507268), never the NRHP point (-110.85363933699995, 32.23543539600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34×40 m modelled block on footprint axes
   (u at 180°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3/3.5/3.5/2.5, identity reassignment cap unfixable): carport rebuilt open post-and-beam per Section 7 (solid mass + double doors removed), larger/denser documented large windows on front/side/rear outer walls, vigas wood (roof) tone not accent-black. Regression vs stage-3: U/courtyard, patio gate, porches, chimney unchanged.

Palette wall [0.56, 0.39, 0.27, 1] / roof [0.52, 0.27, 0.15, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 4.3 m / total 5.2 m — Eave 4.3m/total 5.2m: one story parapet + battered chimney, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 85000081 Wright, Harold Bell, Estate

Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity rests on size/U-plan reassignment (score 0.4, 39.6 m) after rejecting the nearest footprint; unverified
footprintProblem: wrong-building

## Critique
One-story U around courtyard, patio gate wall with arch, carport, tile lean-to and long west timber porch, battered chimney and earthen-brown stucco match the estate description; guest house/garage excluded. Openings are sparse/generic on outer walls and courtyard windows are inferred. Reassignment convergence is plausible but not proven — footprint capped at 2.5, problem flagged wrong-building (risk, not proven wrong).

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: porches attached/legible, flat roofs pale inset, dark glass; bowtie opening shards are painter-sort artifacts. No unevidenced dormers/signage; chimney documented. Bbox openings do not float over the courtyard notch in sculpt.py.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity rests on size/U-plan reassignment (score 0.4, 39.6 m) after rejecting the nearest footprint; unverified
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Open post-and-beam carport now reads correctly in render (solid mass/double doors gone), outer windows are larger/denser, and vigas are wood tone not accent-black. One-story U around courtyard, patio gate arch, tile lean-to, long west timber porch, battered chimney and earthen-brown stucco match Section 7; guest house/garage excluded. Reassignment convergence remains plausible but unproven, so footprint cap is unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, U/courtyard, gate, porches and chimney unchanged; openings regular, bowties painter-sort, no bbox openings over courtyard notch. No unevidenced dormers/signage.
