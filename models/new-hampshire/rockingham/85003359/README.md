---
nrhp_ref: 85003359
name: Porter, General, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: 32--34 Livermore St.
gers_id: ae97f47a-3830-4488-8eb8-75f43574bc44
overture_version: 2
status: finished
lon: -70.7539943
lat: 43.073535029
eave_height_m: 7
total_height_m: 10
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003359
sculpt: sculpt.py
anchor:
  lon: -70.7539943
  lat: 43.073535029
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000fc44549742b051c008c90226708945407eaa0a0d44b051c04cca38a16b8945406743fe9941b051c04da25ef069894540bacb8f0942b051c0590e9997688945409ba9108f44b051c0117008556a894540c5984fb145b051c0fbaf73d3668945401fa2d11d44b051c0617b1cbc658945407289230f44b051c0c6e468e965894540846d7a0643b051c09d7f603365894540fc16427342b051c0e39bb7fb66894540d3895f0c40b051c0b4ef40536589454050d955ed3fb051c0fc3fe2b2658945402def05c13eb051c06167afe364894540a5afd63f3eb051c01fa0fb726689454009b7c6b13fb051c072e0d57267894540e684bf153fb051c02970575469894540556243dc41b051c0463b133f6b894540917d906541b051c0ec037fae6c89454062ce7d8340b051c0c9d177126c894540d9d3693840b051c03f5efef96c8945407a5803ef3fb051c05d77a9c76c894540d9322aba3fb051c05125146c6d8945409da1139d40b051c00917f2086e894540f15a536a40b051c0c108d0a56e894540fc44549742b051c008c9022670894540
  bbox:
  - -70.7542537
  - 43.0733914
  - -70.7537994
  - 43.073735
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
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
  note: ship everything, quality noted; iterate up to 10 while improving; second ref
    on shared GERS ae97f47a with 85001195 (HELD), README finalized manually after
    finalize_county grouping skip
---

# 85003359 — Porter, General, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Identity: confident point-in, merged/shared ae97f47a.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1751 2.5-story white clapboard Georgian gambrel mansion, original 5x2-bay double house central doorway symmetrical windows/chimneys, west front Livermore St, segmental pediment doorway pilasters transom modillions dark green 6-panel door/shutters, 9/9 1st 9/6 2nd, 5 dormers lower gambrel slope (central segmental), 2 white chimneys ridge, c.1809 1-story flat south addition, side/rear additions, 1.5-story carriage house rear connected 2-story addition. Photo west viewed.

## Match decision

Chosen ae97f47a score90 point-in-footprint 617m2 merged complex shared with Haven 85001195; south lobe u-17.5..0.7/v0.7..15 modelled as Porter main+rear/carriage, north lobe Haven. Confident identity, merged footprint flagged.
Anchor = footprint ring vertex-mean (-70.7539943, 43.073535029), never the NRHP point (-70.75397617599998, 43.07344783900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 64.6deg, 18x15m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/dormers as documented; lettering not modelled.

Heights eave 7 m / total 10 m from nomination form and
photo proportion. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85003359 Porter, General, House
Judge agent: b9dd215c-4307-4040-a905-e8d665c42193
Scores: M/O/F/Mat/FP = 4/4/4/4/3 = 3.80
Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: Rear carriage-house block (8x17 m, blank) is oversized for the 1.5-story carriage house plus connector; shrink/fenestrate it and add second-story shutters.
footprintProblem: merged

White 2.5-story gambrel main block (stepped two-gable approximation), 5 dormers on the front lower slope, two ridge chimneys and 5-bay west front match text/photo.
Segmental-pediment door is simplified to a lintel box; dark-green shutters only on the first story though text shows both.
One-story flat south addition present; central dormer segmental arch not distinguished from gabled dormers.
White clapboard, dark-green accent and wood-shingle-toned roof suit the house.
Point-in-footprint identity confident, but GERS ae97f47a is the merged complex shared with Haven 85001195, hence merged.
