---
nrhp_ref: 85001195
name: Haven--White House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 229 Pleasant St.
gers_id: ae97f47a-3830-4488-8eb8-75f43574bc44
overture_version: 2
status: held
lon: -70.7539943
lat: 43.073535029
eave_height_m: 9.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001195.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001195.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001195
sculpt: sculpt.py
anchor:
  lon: -70.7539943
  lat: 43.073535029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000fc44549742b051c008c90226708945407eaa0a0d44b051c04cca38a16b8945406743fe9941b051c04da25ef069894540bacb8f0942b051c0590e9997688945409ba9108f44b051c0117008556a894540c5984fb145b051c0fbaf73d3668945401fa2d11d44b051c0617b1cbc658945407289230f44b051c0c6e468e965894540846d7a0643b051c09d7f603365894540fc16427342b051c0e39bb7fb66894540d3895f0c40b051c0b4ef40536589454050d955ed3fb051c0fc3fe2b2658945402def05c13eb051c06167afe364894540a5afd63f3eb051c01fa0fb726689454009b7c6b13fb051c072e0d57267894540e684bf153fb051c02970575469894540556243dc41b051c0463b133f6b894540917d906541b051c0ec037fae6c89454062ce7d8340b051c0c9d177126c894540d9d3693840b051c03f5efef96c8945407a5803ef3fb051c05d77a9c76c894540d9322aba3fb051c05125146c6d8945409da1139d40b051c00917f2086e894540f15a536a40b051c0c108d0a56e894540fc44549742b051c008c9022670894540
  bbox:
  - -70.7542537
  - 43.0733914
  - -70.7537994
  - 43.073735
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-9): assumptive reassigned north lobe
  of merged/shared GERS ae97f47a-3830-4488-8eb8-75f43574bc44 with Porter 85003359,
  north-lobe strip unmodelled (JUDGE, mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-9): assumptive reassigned
    north lobe of merged/shared GERS ae97f47a-3830-4488-8eb8-75f43574bc44 with Porter
    85003359, north-lobe strip unmodelled (JUDGE, mean 3.40 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001195 — Haven--White House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: assumptive identity_held merged/shared ae97f47a with Porter.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1799/1800 3-story clapboard 5x2-bay Federal, full 3-story ell, low-pitched hipped roof, 2 chimneys behind ridge, south front Pleasant St, west ell wall Richmond St, light buff clapboards white/grey trim black muntins, central 6-panel door pedimented enframement 9 granite steps, 6/6 sash 1st/2nd, 6/3 low 3rd, dentil cornice, Palladian stair window north, false windows east, Federal shed/stable outbuildings rear (not modelled). Photo south front viewed.

## Match decision

REJECTED top 9e2b6ae7 77.5m2 SW - too small for 3-story 5x2+ell, likely outbuilding. Reassigned ae97f47a 617m2 merged footprint (8.4m,score31.6) shared with Porter 85003359 point-in; north lobe u0..17.5/v1..15 is Haven main+ell, south lobe Porter. Assumptive identity_held merged/shared GERS.
Anchor = footprint ring vertex-mean (-70.7539943, 43.073535029), never the NRHP point (-70.75421915599998, 43.07335406300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 64.6deg, 17x14m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 9.5 m / total 11.5 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): Rebuilt as 5x2-bay main (front u=0 end) plus full 3-story narrower ell behind it, within north lobe only; south merged lobe no longer modelled; invented dormer removed; nine granite steps; long side now 2-bay main + ell rhythm, not a second 5-bay front.

## Judge reviews

# Judge review — 85001195 Haven--White House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 2/3/3/4/2 = 2.80
Final scores: 2/3/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Main block and ell are conflated into one 17.5 m-long hip-roofed block with the 5-bay front squeezed onto its 10 m end; rebuild as 5x2-bay main plus full 3-story ell within the north lobe only.
footprintProblem: merged

Three stories, low hip roof, two chimneys, low third-story windows, buff clapboard and pedimented center door are present in outline.
But proportions are wrong: the long v=15 face carries 5 bays x 3 stories like a front, while the actual south front is the narrow end.
An invented dormer appears on the roof; photo/text show none. Nine granite steps are modelled as five.
The extra ell block overlaps the merged complex south of the Haven lobe, risking double-modelling Porter/outbuilding area.
Shared merged GERS ae97f47a with Porter 85003359; identity assumptive after rejecting the small southwest candidate.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: North-lobe strip (v 1.2..5) is unmodelled and east false windows are missing; ell/main junction and Palladian stair window need refinement.
footprintProblem: merged
Improvement vs prior 2.80: rebuilt as 5x2-bay main on the narrow front plus full 3-story narrower ell in the north lobe only, invented dormer removed, nine granite steps.
No regression: long side is now 2-bay main + ell rhythm, not a second 5-bay front. Shared merged GERS with Porter keeps footprintProblem merged; chimneys exceed declared total height.
