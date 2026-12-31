---
nrhp_ref: '71000219'
name: Old Statehouse
state: delaware
county: kent
city: Dover
address: The Green
gers_id: e944c6b1-5854-4b54-bfd7-7b803b203862
overture_version: 2
status: finished
lon: -75.52289090000001
lat: 39.156513475
eave_height_m: 7.6
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000219
anchor:
  lon: -75.52289090000001
  lat: 39.156513475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002f5ee27e76e152c071ec342d0c944340999537d178e152c0b33d1f0a0b94434022ad8ca177e152c07af5961705944340593fec3b75e152c0a4e4d539069443402f5ee27e76e152c071ec342d0c944340
  bbox:
  - -75.5229991
  - 39.1564054
  - -75.5227804
  - 39.1566216
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: dc646ed3-9b69-47b7-a141-8d1540b626dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000219 — Old Statehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Five-bay brick late Middle Georgian, Flemish bond front, marble lintels, fanlight over door, Palladian window center of second floor, shingled hipped roof topped with octagonal cupola; faces west on The Green; attached wings/additions are later enlargements, not the original block (Text Sec.7). Photo p.1: white multi-stage cupola with dome/spire, colonnaded addition at right excluded.

## Match decision

REASSIGNED: top candidate ec249802 (score 90, point-in, unnamed, 302.9m2, irregular SE block) rejected as adjacent addition/neighbour; chosen candidate 2 e944c6b1 named 'The Old State House', score 48.7, dist 12.5m, 275m2, clean 21x13.2m rectangle matching 5-bay west front in photo. NRHP point falls in the addition complex.
Chosen GERS e944c6b1-5854-4b54-bfd7-7b803b203862 v2, score 48.7, dist 12.5 m,
area 275.0 m2, Overture height 5.045135974884033, name 'The Old State House',
evidence ['dist 12.5m', "name-sim 0.85 'The Old State House'"]. NRHP point [-75.52265763699995, 39.156380554000066] (never the anchor).
Anchor = footprint ring vertex-mean (-75.52289090000001, 39.156513475), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 7.6 m, total 17.4 m. Eave 7.6/hip ridge 10.8m (2 tall stories, photo), cupola dome/spire to 17.4.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

5. Stage-5 fix (judge HELD 3.3): squat conical cupola replaced with the photo's tall white multi-stage cupola — square stage with arched openings, cornice/balustrade slab, arched octagonal lantern, smaller upper octagonal stage, stacked dome and weathervane finial to the same 17.4 m total. Palladian window made tripartite, pedimented door surround and basement windows added. Render checked: cupola silhouette now tall/staged, main fenestration regularity unchanged.

## Judge reviews

Final scores: 3.0/3.5/2.5/3.5/4.0 = 3.3
Verdict: HELD
Largest discrepancy: Cupola is squat with a conical cap instead of the tall white multi-stage domed lantern in the nomination photo.
footprintProblem: none

Independent critical judge (KJ3), did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render and sculpt.py against nomination Text Sec. 7 and Photos p. 1 (cache-K1).

Justification: The two-story five-bay brick block, hipped shingled roof, regular tall windows, center door with fanlight, and Palladian center window are present, and brick/dark-roof/cream-trim palette is broadly right. However the Palladian window is a single wide arch rather than a tripartite composition, the door lacks its pedimented surround, basement windows are absent, and side/rear bays are inferred. The decisive silhouette error is the cupola: the photo shows a tall square stage, balustrade, arched octagonal lantern, smaller upper stage, dome, and weathervane, while the model compresses this into short cylinders with dark accent boxes and a pointed cone. No regularity regression in the main fenestration; the cupola detail is the regression/silhouette failure.

Identity: Confident. The chosen named 'The Old State House' rectangle (21 x 13.2 m) fits the five-bay original block; rejecting the point-in irregular addition complex and excluding later colonnaded wings is correct, so footprint fit is strong despite the NRHP point falling in the addition.

## Re-judge stage 5 (KR4, independent, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: Cupola dome is still stacked cones rather than the photo's smooth hemispherical dome, and the balustrade is only a slab.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Stage-5 fix verified in candidate (=stage-5.gltf) render vs stage-3 and Photo p.1: squat conical cupola replaced by a tall white multi-stage cupola — square stage with arched openings, cornice/balustrade slab, arched octagonal lantern, smaller upper octagonal stage, stacked dome and weathervane finial to 17.4 m — matching the photo silhouette far better. Palladian window now tripartite, pedimented door surround and basement windows added, addressing the prior judge's listed gaps. No regression: five-bay brick block, hipped shingled roof, regular tall windows and centre fanlight door unchanged; brick/dark-roof/cream-trim palette right. Identity confident: named 'The Old State House' 21x13.2 m rectangle, later colonnaded addition correctly excluded. Pass bar met (mean 3.6, none <3, footprint 4.0).
