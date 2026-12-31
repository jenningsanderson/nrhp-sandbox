---
nrhp_ref: 83001148
name: Lane, Deacon Samuel and Jabez, Homestead
state: new-hampshire
county: rockingham
city: Stratham
address: Portsmouth Ave.
gers_id: 6545b4ab-e70e-43ea-95c9-b3c58ba33127
overture_version: 1
status: held
lon: -70.916444333
lat: 43.022472817
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001148
sculpt: sculpt.py
anchor:
  lon: -70.916444333
  lat: 43.022472817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000086281543a8ba51c0297ee772de824540e10621c5a5ba51c0a6fbef77de82454076c6f7c5a5ba51c0ff12a749df824540f34300cba5ba51c0df8b2fdae3824540ce058948a8ba51c0cd4e50d4e382454086281543a8ba51c0297ee772de824540
  bbox:
  - -70.9165212
  - 43.0224136
  - -70.9163678
  - 43.0225785
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-8): assumptive 222.2m2 L footprint
  22.0m score 18.0, no name/address proof, unmodelled west strip unaccounted (JUDGE,
  mean 3.40 HELD)'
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
    noted, iteration continues; identity_held (rockingham-8): assumptive 222.2m2 L
    footprint 22.0m score 18.0, no name/address proof, unmodelled west strip unaccounted
    (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001148 — Lane, Deacon Samuel and Jabez, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1807 Federal principal dwelling of 4-building homestead: 2-story 5x2-bay clapboard, hipped asphalt roof, two interior brick chimneys N/S roof planes triple-arch caps, cornerboards, molded cornice, flared water table, granite foundation, west facade center pedimented entrance tapered pilasters/full entablature 5-light transom, 9/6 sash with cornices below, blinds/shutters, 2-story hip ell rear (east) slightly lower with massive center chimney. Photo 1 viewed (west facade, snow). Other complex buildings not in footprint, not modelled.

## Match decision

Chosen 6545b4ab dist22.0m 222.2m2 score18.0, only candidate <=125m; large L footprint main+ell on Portsmouth Ave. Assumptive identity_held (<=25m, size/plan convergence, no name/address proof). Chosen GERS `6545b4ab-e70e-43ea-95c9-b3c58ba33127` v1, score 18.0,
dist 22.0 m, area 222.2 m².
Anchor = footprint ring vertex-mean (-70.916444333, 43.022472817), never the NRHP point
(-70.91624897699995, 43.02275767400005).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 90.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 6.6 m / total 9.2 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Ell rebuilt as narrower 2-story hip ell behind east/rear elevation (u1.5-7.5, v-6.2..-2) inside rectangular footprint, main block shallowed accordingly, instead of full-depth south strip; blinds both stories all 5 front bays; chimneys brick-toned (roof mat) not green-black. Identity remains assumptive, unproven.

## Judge reviews

# Judge review — 83001148 Lane, Deacon Samuel and Jabez, Homestead
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 3/4/3/4/3 = 3.40
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Ell is modelled as a full-depth strip at the south end, not the narrower 2-story hip ell behind the east (rear) elevation; fix ell axis/width and prove identity.
footprintProblem: unsure-match

West facade correctly 5 bays, center pedimented door, 2-story hip roof, two ridge chimneys and a third ell chimney.
But the footprint is a plain 18.2x12.4 m rectangle, not the claimed L; splitting it into main plus full-depth south strip misplaces the rear ell.
Shutters appear only on first-story front windows though text/photo show blinds both stories; chimney accent is dark green-black, not brick.
White clapboard, cornice/water-table bands and proportions otherwise fit the Federal principal dwelling.
Identity assumptive only: 22 m away, score 18, no name/address proof, other homestead buildings absent.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Prove the assumptive identity and account for the unmodelled west strip of the rectangular footprint (u -6.5..-3.8); the 15.4 m main block is overlong for a 5-bay house.
footprintProblem: unsure-match
Ell fix is real vs prior 3.40 (same mean): narrower 2-story hip ell now behind the east/rear elevation, blinds both stories, chimneys no longer green-black.
No regression: fenestration regular, ell silhouette correct. Mean held down by identity/footprint, not the fix; chimney tone is grey-brown, not brick.
