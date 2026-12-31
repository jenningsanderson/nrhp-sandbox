---
nrhp_ref: '83001397'
name: Samuel Lindsey House
state: delaware
county: new_castle
city: McClellandville
address: New London Rd.
gers_id: e17d48c6-1257-49b2-ba3d-f2e5c13bc28f
overture_version: 3
status: finished
lon: -75.7766881
lat: 39.707521633333336
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001397
anchor:
  lon: -75.7766881
  lat: 39.707521633333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000003da0c26b4f152c067e0360994da43402bc0779bb7f152c0694e03ab8fda43405b47b0ccb6f152c03ad09e268eda43409d989aa9b5f152c0e0980a968fda4340926346d3b4f152c0f9e010058eda4340282cf180b2f152c051aad8f390da434003da0c26b4f152c067e0360994da4340
  bbox:
  - -75.7768315
  - 39.7074591
  - -75.77652
  - 39.7076427
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001397 — Samuel Lindsey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text D: 'brick, two-and-a-half story, mansard-roofed Second Empire style dwelling'; 'plan of the main block is nearly square with an original two story, brick flounder extending from the rear elevation'; 'symmetrically arranged five bay facade'; center 'double doors on the first floor, a projecting bay window on the second floor, and a double dormer at the roof level'; 'full length porch supported by five chamfered posts'; 'Segmental dormers pierce the mansard roof; three on the facade and rear, and two on each of the side elevations'; 'massive molded box cornice with a paneled frieze and paired brackets'; slate shingles patterned. Photos: facade from NE, NW side + flounder, rear SW with later fire escape (not modelled).

## Match decision

Top candidate chosen: exact name 'Samuel Lindsey House', score 47.9, dist 8.3 m, area 265.2 m2. Footprint ANG39: main u-2.6..13.0 v-6.8..6.8, flounder u-10.4..-2.6 v0..6.7 (NW half). Facade taken as NE end (u=13, toward New London Rd; porch within footprint u11.6..13) — orientation inference flagged.
Identity confidence: confident identity; facade-end orientation inferred from road/photo captions. Chosen GERS e17d48c6-1257-49b2-ba3d-f2e5c13bc28f v3,
score 47.9, dist 8.3 m, area 265.2 m2,
Overture height 4.968257427215576, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Samuel Lindsey House",
evidence ['dist 8.3m', "name-sim 0.65 'Samuel Lindsey House'"]. NRHP point [-75.77643988499995, 39.70759025500007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7766881, 39.707521633333336), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.4 m. Main eave/cornice 7.0/mansard top 10.4 m (2.5-story Second Empire, Photos pp.1-3).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 83001397 Samuel Lindsey House (NJ24, separate critical judge, did not sculpt)

Final scores: 3.5/4.0/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: The Second Empire mansard is modelled as a straight hipped roof and the three documented rear dormers are missing, weakening the roof silhouette from behind.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Samuel Lindsey House" on New London Rd.; facade taken as the NE end toward the road, an orientation inference flagged in the README.

Justification: Cached nomination text and Photos 17-19 in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001397.png and viewed. Massing 3.5: nearly square 2.5-story main block, full-length facade porch and lower two-story rear flounder are correctly hierarchised, but the mansard profile is a plain hip and the flounder shed roof is cruder than photographed. Openings 4.0: symmetrical five-bay facade with center double doors, projecting second-floor bay and wider center dormer, three facade dormers and two per side, regular side bays; rear dormers absent. Features 3.5: five porch posts, cornice band with facade brackets, steps and chimneys present; segmental hood moldings, patterned slate and jigsawn porch brackets are not modelled. Materials 3.5: red-brick palette/texture, grey-blue slate roof and dark accent are correct (renderer shows wall texture as beige; palette judged from sculpt.py), though the frame bay window is given brick. Footprint 3.5: 265.2 m2 outline is filled by main block, porch and flounder with a plausible split; facade-end orientation remains inferred.
