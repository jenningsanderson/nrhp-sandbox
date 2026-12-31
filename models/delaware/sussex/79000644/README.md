---
nrhp_ref: '79000644'
name: Brick Hotel
state: delaware
county: sussex
city: Georgetown
address: The Circle
gers_id: 823f582e-d576-4ea9-9ef6-bf4dc237c5e3
overture_version: 2
status: finished
lon: -75.386224125
lat: 38.6895267
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000644
anchor:
  lon: -75.386224125
  lat: 38.6895267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f185240eb4d852c0dd81959e445843408b86318eb6d852c082583673485843408210dabcbbd852c027b6cc33405843401eb0613cb9d852c082df2b5f3c584340f185240eb4d852c0dd81959e44584340
  bbox:
  - -75.3864586
  - 38.6893424
  - -75.3859897
  - 38.689711
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 32aa2aba-c63d-415a-9137-d496c17638be
  judge_agent: 645464d1-6c04-4f44-99cc-0a3729d12ab8
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000644 — Brick Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7: 'seven-bay, double-pile, two-story-and-attic structure with a rear one-story original... kitchen wing and a larger one-story modern wing dating from the 1930s'; 'walls... red brick laid in Flemish bond... double end chimneys... joined by curtain walls at the ridge'; 'roof is now slate-tiled... modern flat verandah roof extends outward from the front'; 'Both front and back slopes contain four dormer windows... front... pedimented dormers with arched tops'; centre first-floor Greek Revival door. Photos 1 front+1936 rear wing, 2 front+drive-in, 3 rear wing along street.

Match decision: REASSIGNED: top candidate cf4f57a9 (Family Court, point-in-footprint score 90, 1058.7 m2) rejected by name/use — NRHP point falls in neighbouring Family Court. Chosen candidate 2: GERS 823f582e-d576-4ea9-9ef6-bf4dc237c5e3 v2, score 24.5, dist 36.7 m, area 721.7 m2, name 'The Brick Hotel', Overture height 6.12 m. Rectangle footprint merges main block (NE) + 1-story rear wing (SW) and overstates depth; model splits the two masses inside it. Footprint problem: merged rectangle, anchor unverified.
Identity confidence: confident by exact name + Circle location despite low score; top candidate is a different named building.
NRHP point [-75.38658453699998, 38.689832006000074] (never the anchor). Anchor = footprint ring
vertex-mean (-75.386224125, 38.6895267), unverified. No Mapillary used;
NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, and documented
   features (see sculpt.py); lettering/signage not modelled.

Heights: eave 7.2 m, total 10.8 m. Main eave 7.2 m (2 story + attic), ridge 10.8 m, portico flat roof 7.3 m, 1-story rear wing 4.0 m, from Photos 1-3 vs 16 m seven-bay front. Overture height 6.12 m below ridge.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Render checked against nomination
photos; obvious errors fixed before stage-3.

## Judge reviews

# Judge — 79000644 Brick Hotel (independent, did not sculpt)

Final scores: 4.0/3.5/4.0/3.5/3.0 = 3.6
Verdict: PASS
Largest discrepancy: Merged rectangle footprint forces an inferred main-block/rear-wing split and depth; centre front window overlaps the centre door.
footprintProblem: merged

Justification: Massing/roof 4.0 — seven-bay double-pile two-story-and-attic main block, slate gable, flat verandah roof and long one-story rear/1930s wing match Photos 1-3. Openings/bays 3.5 — regular seven bays both floors, centre Greek Revival door and wing windows present, but centre door is superimposed on a centre window and gable-end three-bay rhythm is inferred. Features 4.0 — six tall portico columns, four front pedimented dormers plus four rear, double end chimneys joined by curtain walls, drive-in canopy all present. Materials/color 3.5 — red-brick palette/texture, slate roof and pale portico trim per Sec.7 (render washes brick pale). Footprint fit 3.0 — model fills the named footprint extent but the rectangle merges main block and wing and overstates depth, so the split is inferred and anchor unverified. Regression/detail: openings regular, dormer/chimney silhouettes correct, no invented ornament beyond the door/window overlap.
Identity: Confident — reassignment away from the point-in-footprint Family Court to the candidate named "The Brick Hotel" on The Circle is correct; form, portico, dormers and wing in photos match this building, not the top candidate.
