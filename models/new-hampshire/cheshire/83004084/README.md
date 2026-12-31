---
nrhp_ref: 83004084
name: Townsend Farm
state: new-hampshire
county: cheshire
city: Dublin
address: E. Harrisville Rd.
gers_id: 791b92fd-bdba-4852-8c09-e74be5fc51e8
overture_version: 4
status: finished
held_reason: null
lon: -72.03834175
lat: 42.917553749999996
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004084
sculpt: sculpt.py
anchor:
  lon: -72.03834175
  lat: 42.917553749999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000006137f14750252c0ad156d8e737545400cea5be6740252c00d52f01472754540f38de89e750252c02b6b9be271754540e222f774750252c0cc96ac8a707545403dd68c0c720252c096218e7571754540077b1343720252c0e947c3297375454012dbdd03740252c0848252b47275454053ca6b25740252c030f488d17375454006137f14750252c0ad156d8e73754540
  bbox:
  - -72.038429
  - 42.917497
  - -72.038211
  - 42.917597
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 83004084 — Townsend Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

White painted frame in two sections: oldest 1.5-story 5-bay low-eaved cape cottage 6/6 windows with 8/8 dormer and circular gable window added by Brush; main front 2.5-story Greek Revival section 2/2 fenestration; smaller shed additions at back; large barn at rear. Photos 1 and 3 viewed: taller gabled main block west, long low cape east, dormer on cape front slope, round window in east gable, barn separate to east/rear.

## Match decision

ASSUMPTIVE identity_held: chosen 2nd candidate 791b92fd 113.0m2 dist24.7m irregular west footprint (two-section house+sheds); REJECTED top 47488f2b 118.3m2 dist24.0m simple rectangle east as the large barn seen east/rear in Photo 3. Both <=25m, no name/address in Overture; identity_held flagged.
Chosen GERS `791b92fd-bdba-4852-8c09-e74be5fc51e8` v4, score 15.3, dist 24.7 m, area 113.0 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.03834175, 42.917553749999996), never the NRHP point (-72.03831421999996, 42.91781996200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 10°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 6.2 m / total 8.8 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004084 Townsend Farm
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Cape front is overcrowded with five windows plus door; reduce to a true five-bay rhythm without door/window crowding.
footprintProblem: unsure-match
Taller Greek Revival main block west, long low Cape east, Brush dormer and circular east gable window match photos 1 and 3.
Reassignment away from the eastern barn rectangle to the irregular western footprint is well argued, though still identity-held with no name/address convergence.
Main/cape height contrast, chimneys and white frame palette are convincing; rear shed fills the footprint notch plausibly.
Detail pass: round window and dormer are correct silhouette features; only bay crowding is a regression.
