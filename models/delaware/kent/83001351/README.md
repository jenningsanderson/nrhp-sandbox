---
nrhp_ref: '83001351'
name: Reed House
state: delaware
county: kent
city: Leipsic
address: Lombard St.
gers_id: 2b782324-cf8b-405a-983d-cc1afdc90aa6
overture_version: 1
status: finished
lon: -75.512904
lat: 39.24220331428571
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001351
anchor:
  lon: -75.512904
  lat: 39.24220331428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d5d237c4d3e052c0dcf5d214019f434010470d5cd4e052c0771cf5c6ff9e43405ed0e748d3e052c05432a59afe9e4340cace914bd2e052c0f4db7cc8009f43409a305008d3e052c064350296019f4340f3bdd06dd3e052c0be24dfb6009f4340d5d237c4d3e052c0dcf5d214019f4340
  bbox:
  - -75.5129614
  - 39.2421449
  - -75.5128354
  - 39.2422359
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001351 — Reed House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-1511: "two-story braced frame dwelling consists of a sixteen by twenty foot one-room plan with a later one-story frame wing from the east gable end", 3-bay facade center door flanked by 4/4 sash, green composition shingle, gable roof shallow boxed cornice, tetra-style front porch squared supports shed roof, gable-end chimney pile. Photos pp.1-3: screened full-width front porch, 3 upper windows, shingled walls, 1-story gable wing at side with door, single large chimney at main gable end by wing.

MATCH: Top candidate chosen: exact name "Reed House", score 44.8, dist 20.2 m, area 54.6 m2. Footprint = main block NW strip (porch included) + 1-story wing NE, matching 16x20 ft core + wing.

Identity confidence: confident (exact name; plan matches). Chosen GERS 2b782324-cf8b-405a-983d-cc1afdc90aa6 v1,
score 44.8, dist 20.2 m, area 54.6 m2,
Overture height None, sources ['OpenStreetMap'], name 'Reed House',
evidence ['dist 20.2m', "name-sim 1.00 'Reed House'"]. NRHP point [-75.51263306799996, 39.242120887000056] (never the anchor).
Anchor = footprint ring vertex-mean (-75.512904, 39.24220331428571), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 5.6 m, total 8.8 m. Eave 5.6/ridge 8.2 m, chimney 8.8 m from Photos pp.1-3 (2-story, steep gable); no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: porch merged into main-block footprint strip; facade set back from footprint edge inferred.

## Stage 5 (fix round, judge KJ9 HELD 3.10)
Addressed largest discrepancy + judge fix order: full-width front porch now
screened on front and both returns (dark screen planes, white panel framing,
mid-rail, X-braced lower panels per Photos 7-8) instead of open rail;
chimney pile moved from wing end to far gable end opposite the wing;
main ridge lowered 8.2→7.4 m (~35°) and wing ridge 5.0→4.4 m (clearly
below main eave); walls greened to documented green composition shingle
[0.30,0.44,0.34]. Regression check: window/bay rhythm unchanged and
regular, no added complexity without photo evidence, silhouette now
screened-porch + lower roofs. Ran no-args OK (802 tris), copied
candidate.gltf to rounds/stage-5.gltf, rendered and viewed front/rear:
screening, X panels, far-end chimney and lower wing all read correctly.

## Judge reviews

Final scores: 3.0/3.5/2.5/3.0/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Screened full-width front porch — the house's dominant feature in Photos 7-8 — is modelled as an open column-and-rail porch with no screening, and the chimney pile sits at the wing end rather than the far gable end shown in the photos.
footprintProblem: merged
Judge KJ9, separate critical judge (did not sculpt). Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Identity: confident — exact name "Reed House" in Overture, plan (main block + porch strip + 1-story east wing) matches the 16x20 ft core + wing; porch is merged into the main-block footprint strip so the facade setback is inferred, model offset ~0.45 m in v. Massing: 2-story main block + 1-story gable wing correct, but main roof is too steep/tall (ridge 8.2 m, ~45 deg vs ~35 deg in photos) and wing ridge 5.0 m nearly reaches the main eave where the photo wing is clearly lower with a shallower roof; main block 5.4x5.1 m is squarer than the 16x20 ft plan. Openings: 3-bay facade, centre door flanked by sash, 3 upper windows, wing door/window all correct; rear/side bays inferred. Features: boxed cornice and squared porch supports present, but porch screening, its panelled screen framing, and correct chimney end are missing/wrong. Materials: shingle-wall texture present but wall colour renders pale tan-grey rather than the documented green composition shingle. Regularity: windows regular, no regression. Fix order: screen the porch, move chimney to far gable end, lower both ridges, green the walls.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/4.0/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Chimney pile is rendered in the green shingle wall material rather than the brick shown in the photos, and the main block remains squarer than the 16x20 ft plan.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf and rendered fresh; compared with cache-K7 nomination text/photos 7-9 and stage-3 render. Stage-5 fix addressed the prior largest discrepancy and full fix order: full-width porch now screened on front and both returns with white panel framing, mid-rail and X-braced lower panels; chimney moved to far gable end opposite wing; main ridge lowered to 7.4 m and wing ridge to 4.4 m, clearly below main eave; walls greened to documented green composition shingle (embedded wall texture mean RGB ~76,112,86; flat render ignores texture). Massing 3.5, openings 3.5 (regular 3-bay facade, centre door, 3 upper windows, wing door/window), features 4.0, materials 3.5, footprint 3.5 (porch merged into main-block strip, facade setback inferred). Regression: bay rhythm unchanged and regular, screening/X-panels are photo-evidenced, silhouette improved. Identity: confident (exact name Reed House, main+porch strip+1-story east wing matches plan).
