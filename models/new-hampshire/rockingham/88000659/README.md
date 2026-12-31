---
nrhp_ref: 88000659
name: Gilman, Maj. John, House
state: new-hampshire
county: rockingham
city: Exeter
address: 25 Cass St.
gers_id: f805e7ef-2b59-4ae0-b1b2-1c9f31c890aa
overture_version: 2
status: finished
held_reason: null
lon: -70.95449404
lat: 42.98439022
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000659
sculpt: sculpt.py
anchor:
  lon: -70.95449404
  lat: 42.98439022
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000060d2736616bd51c04103fbf9007e45407e61e8c715bd51c005758016017e4540f5d901d715bd51c0dbdb2dc9017e454096d1c8e715bd51c01179268f027e45406abc749318bd51c070f72812027e4540d06d783018bd51c0a2bb7f87fd7d454072b6ca5d15bd51c0e939330bfe7d4540aea0698915bd51c0b939950c007e454018def64e16bd51c0b90b83e8ff7d454060d2736616bd51c04103fbf9007e4540
  bbox:
  - -70.954625
  - 42.9842996
  - -70.9544291
  - 42.9844531
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000659 — Gilman, Maj. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity_held assumptive match, see match decision. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

c.1737 Georgian 2.5-story gambrel, 5x3-bay main block 40x30ft, clapboard, asphalt gambrel, symmetrical west facade, classical pedimented doorway fluted pilasters, tall narrow 4/4 sash crown caps, two chimneys (south larger), SW ell c.1780, NE ell to barn, south 1-story 5ft shed projection incl 12x15ft ell, rear two gable ells + deck. Photos 3 (front/south) and 5 (rear ells/barn) viewed.

## Match decision (assumptive identity_held)

Chosen GERS `f805e7ef-2b59-4ae0-b1b2-1c9f31c890aa` v2, score 9.9, dist 30.1 m,
area 198.2 m². REJECTED top 96473333 barn-class 83.7m2 12.2m (carriage/connected barn east, too small for 40x30ft=111m2 main block plus ells) and 43ec426d 226.7m2 east neighbour. Chosen f805e7ef 198.2m2 30.1m westmost on Cass St: west facade, main block+SW ell+rear ells; 25-50m but road/size/orientation convergence, assumptive flagged. Adjoining 77cc231f NE ell/barn not in chosen footprint, flagged.
Anchor = footprint ring vertex-mean (-70.95449404, 42.98439022), never the NRHP point
(-70.95405539299998, 42.98429809400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 90°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps and documented detail;
   lettering not modelled.

Heights eave 6.0 m / total 9.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Invented freestanding entry columns removed; flat fluted-pilaster doorway with capitals, entablature and triangular pediment flush on facade; rear ells lowered/narrowed to 1.5-story scale; south shed no longer overlaps SW ell; larger south chimney darker/smaller, north stack painted. Match remains assumptive.

## Judge reviews

# Judge review — 88000659 Gilman, Maj. John, House
Judge agent: 8747b610-6435-4fc4-a684-32b6f9d18342
Scores: M/O/F/Mat/FP = 3/4/3/4/3 = 3.4
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Flatten the invented columned entry porch to the documented flat fluted-pilaster doorway with full pediment, and verify the assumptive match/NE-ell exclusion.
footprintProblem: unsure-match
Main block 12.2x9.1m matches documented 40x30ft, two-slope gambrel and tall narrow 5-bay west facade with crown caps read correctly against Photos 3/5.
South side is over-massed: SW ell plus a second shed projection overlap, and both rear gable ells are tall/wide versus the 1.5-story ells and deck in Photo 5.
Entry columns at v=10.85 invent a porch; Section 7 describes pilasters and pediment flush on the facade, no freestanding columns.
White clapboard/asphalt palette is right, but both chimneys are pale trim and oversized; only the smaller north stack is painted white, the larger south stack should read darker.
Identity remains assumptive (30.1m, score 9.9, NE ell/barn in adjoining footprint excluded); road/size/orientation convergence is plausible, not verified.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Assumptive match with NE ell/barn in the adjoining footprint still excluded; south ell/shed cluster remains bulky.
footprintProblem: unsure-match
Improvement vs prior 3.40: invented freestanding entry columns removed for a flush fluted-pilaster doorway with capitals, entablature and triangular pediment; rear ells lowered to 1.5-story scale, shed/ell overlap removed, larger south chimney darker/smaller.
No regression: gambrel silhouette and tall narrow 5-bay facade unchanged and correct.
