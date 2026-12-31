---
nrhp_ref: 89000449
name: Adams, Dr. Daniel, House
state: new-hampshire
county: cheshire
city: Keene
address: 324 Main St.
gers_id: 42fd1d8b-346e-43c7-8f18-c96990961f71
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-12): ASSUMPTIVE identity_held (strong
  convergence): chosen 42fd1d8b 502.7m2 dist7.4m score32.6, long E-W outline = main
  block+ell+garage amalgam east of Main St as documented. REJECTED e0b8d59e 188.0m2
  dist15.2m south neighbour (too small/short for documented... footprint fit 3 (JUDGE,
  mean 3.2 HELD)'
lon: -72.2765224
lat: 42.9251852
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000449.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000449.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000449
sculpt: sculpt.py
anchor:
  lon: -72.2765224
  lat: 42.9251852
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004d840d4faf1152c01cea77616b764540e8a4f78daf1152c05680ef366f76454055fa0967b71152c0aa0eb9196e764540d21bee23b71152c0707841446a7645404d840d4faf1152c01cea77616b764540
  bbox:
  - -72.276819
  - 42.925118
  - -72.276325
  - 42.925269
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
    noted, iteration continues; identity_held (cheshire-12): ASSUMPTIVE identity_held
    (strong convergence): chosen 42fd1d8b 502.7m2 dist7.4m score32.6, long E-W outline
    = main block+ell+garage amalgam east of Main St as documented. REJECTED e0b8d59e
    188.0m2 dist15.2m south neighbour (too small/short for documented... footprint
    fit 3 (JUDGE, mean 3.2 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89000449 — Adams, Dr. Daniel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: assumptive nearest <=25m; long amalgam outline convergence; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Evidence read/viewed: NPS Section 7 + Photos (west gable facade, SW view along south facade). c.1795 2-story gable-end-to-street Federal/Greek Revival house, weatherboard, slate roof, granite foundation; west facade 5 bays both stories, 2 gable windows, projecting 1-story entrance porch with pediment; smaller 2-story ell east, then 1.5-story 3-bay garage (reworked barn) east; 6 south 2nd-story windows; three brick chimneys; basement exposed east/north.

## Match decision

ASSUMPTIVE identity_held (strong convergence): chosen 42fd1d8b 502.7m2 dist7.4m score32.6, long E-W outline = main block+ell+garage amalgam east of Main St as documented. REJECTED e0b8d59e 188.0m2 dist15.2m south neighbour (too small/short for documented amalgam, wrong side).
Chosen GERS `42fd1d8b-346e-43c7-8f18-c96990961f71` v4, score 32.6, dist 7.4 m, area 502.7 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.2765224, 42.9251852), never the NRHP point (-72.27688985199995, 42.92509705900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.
5. Fix round (stage-5): frame rotated −6°→+5° onto footprint long axis and main/ell/garage re-rooted and widened to fill amalgam outline, garage lowered to 1.5 story, ell south porch added, west-facade shutters added, chimneys brick-brown (accent recoloured, was near-black), granite foundation band grey. Judge 3/4/3/3/2=3.0 HELD, footprintProblem merged — amalgam outline remains ML rectangle, not stepped plan.

Heights eave 6.8 m / total 9.6 m from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 89000449 Adams, Dr. Daniel, House
Judge agent: separate judge
Scores: M/O/F/Mat/FP = 3/4/3/3/2 = 3.0
Final scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Model frame u at -6 deg runs ~11 deg across the footprint's long axis (about +5 deg), so blocks cross the amalgam outline diagonally and underfill it (about 373 vs 502.7 m2); rotate/re-root main-ell-garage to the footprint axis.
footprintProblem: merged
Identity scrutiny: long E-W amalgam east of Main St at 7.4 m with the smaller south neighbour rejected is convincing for main+ell+garage, but the ML rectangle is a merged outline, not the stepped plan.
Massing sequence and west 5-bay/two-gable-window facade, pedimented entrance porch, six south upper windows, three chimneys and three garage doors match Section 7/photos and window rhythm is regular.
Ell's documented south porch is missing, garage block is oversized relative to the photographed 1.5-story reworked barn, and no shutters are modelled.
White weatherboard/dark slate are right, but brick chimneys and granite foundation read as near-black accent rather than brick/granite.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Rebalance main/ell/garage proportions within the amalgam (ell and garage lengths exceed the main block) and remove the shutters flanking the entrance door.
footprintProblem: merged
Frame rotated to the footprint long axis and blocks re-rooted to fill the outline, garage lowered to 1.5 stories, brick chimneys and granite foundation correct the stage-3 diagonal underfill; window rhythm regular.
Regressions/detail defects: lower shutters flank the door, shutter colour is brick-brown not the dark shutters in photos, and the long ell south porch is not clearly evidenced in the south photo; improvement only 3.0 to 3.2.
