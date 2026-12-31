---
nrhp_ref: '78000909'
name: Augustine Paper Mill
state: delaware
county: new_castle
city: Wilmington
address: N. Brandywine Park Dr.
gers_id: 8e279c8a-3593-4f7d-9990-7d9e5367671d
overture_version: 2
status: finished
lon: -75.55679725454546
lat: 39.761914363636365
eave_height_m: 11.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000909
anchor:
  lon: -75.55679725454546
  lat: 39.761914363636365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000a73ffb91a2e352c01b7a30ce84e14340da6e27b6a7e352c072aa10ea7de14340acc8e880a4e352c0f872fad577e1434025085740a1e352c002fb9e477be143407e95d7a5a1e352c03df9aa4b7ce14340c14e56b19de352c0accabe2b82e1434068c1d54b9de352c0f928c8748de143401812e62ca2e352c06622b60595e143402e8d5f78a5e352c01fe6817e95e1434088a7b283a5e352c05753a3a190e143400c361a65a2e352c04315489a89e14340a73ffb91a2e352c01b7a30ce84e14340
  bbox:
  - -75.5571113
  - 39.7614696
  - -75.5564756
  - 39.7623747
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000909 — Augustine Paper Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'seven of the nineteenth-century mill buildings... all built of stone'; oldest No.7 farthest north, 'gable end to the river', race arch, 'three-story mill... randomly-laid stone... brick surrounds and segmentally-arched heads... twelve-over-twelve lights... slate roof. At the peak are several clerestory windows'; Nos.4-6 south, two levels, clerestory peaks, slate replaced by corrugated iron; support buildings with 'corbelled brick cornices'. Photos 1-4 viewed: bent stone complex along river, tall brick stack.

## Match decision

Top candidate accepted: score 120.0, point-in-footprint, dist 0.0 m, area 2817.1 m2, polygon-overlap 1.00. Footprint merges the bent mill range (No.7 north + Nos.4-6 south + support buildings); second candidate north is the adjacent later complex, not modelled. Internal split inferred from text/photos.
Chosen GERS 8e279c8a-3593-4f7d-9990-7d9e5367671d v2, score 120.0, dist 0.0 m,
area 2817.1 m2, Overture height 10.488921165466309, name None,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.55667892120856, 39.762065140460095] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55679725454546, 39.761914363636365), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: North original stone mill (3-4 levels, slate gable to river, clerestory, race arch), middle and south-west two-level stone mill ranges with clerestory gable roofs following the bent footprint, corbelled brick cornices, tall brick stack.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 11.0 m, total 15.0 m. Original mill No.7 eave 11 m, slate ridge 15 m with clerestory (Photos 1-3; Overture height 10.5 m); brick stack modelled to 26 m, excluded from total.

## Uncertainties

Building-by-building split inside merged footprint inferred; modern additions abutted to early buildings not separated; stack position approximate from Photos 1-2.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

## Stage 5 fix (HELD, judge NJ15 largest discrepancy)
Building-by-building identity made legible: No.7 remodelled at
footprint width (~16 m, u34-50.5, v-1..15, not 32 m) with gable end
west to the river and race arch centred in that gable end (Photo 3);
Nos.4-6 split into two parallel ranges (east/west, separate
eaves/ridges/clerestories/cornice bands) abutting No.7 at u=34 with no
gap; south-west arm rebuilt as a diagonal gabled range following the
bent footprint, its junction inside the middle range so ranges abut
without gaps/overlaps. Invented flat-roofed block in the bend removed.
Arched sash rows added to previously blank gable/east/west elevations,
regular rhythm throughout. `candidate.gltf` = `rounds/stage-5.gltf`
(cmp-verified), render checked. Pending independent re-judge; status
remains held.

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000909 Augustine Paper Mill
Final scores: 3.5/3.0/3.0/4.0/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The bent complex is three overlapping/gapping rectangular ranges plus an invented flat-roofed block in the bend, so building-by-building identity (No.7 vs Nos.4-6) is not legible.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stone ranges following the bent footprint, taller northern No.7 with gable to the river, clerestory boxes, corbelled cornice band, arched sash rows and the tall stack give the right overall silhouette against Photos 1-3. Against that, No.7 is modelled 32 m wide, the middle and south-west ranges meet with gaps/overlaps rather than abutting as in the aerials, the support block in the bend is conjectural, several elevations (gable ends, east walls) are blank, and the race arch sits in a long wall rather than the gable end shown in Photo 3. Materials from palette/baseColor (stone texture WALL 0.55/0.50/0.43, slate-grey roof; renderer beige not penalised) suit the randomly-laid stone and slate/corrugated roofs.
Identity: Confirmed as the complex — point-in-footprint, polygon overlap 1.00 — but the footprint merges No.7, Nos.4-6 and support buildings, so the internal split is inferred and modern additions are not separated.

# Re-judge NR15 (separate judge, did not sculpt/fix) — 78000909 Augustine Paper Mill, stage-5
Re-judge scores: 4.0/3.5/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Support buildings and modern additions inside the merged footprint are not separated, and No.7's clerestory reads as a crude roof box.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 fixes the NJ15 defect — No.7 at footprint width with gable end to the river and race arch centred in it, Nos.4-6 as two parallel abutting ranges with separate eaves/ridges/clerestories, diagonal south-west arm following the bent footprint, invented bend block removed, arched sash rows on previously blank elevations; render matches the bent stone complex and tall stack of Photos 1-3 with regular rhythm and no gaps/overlaps regression. Materials from palette/baseColor (stone WALL 0.55/0.50/0.43, slate-grey roof; renderer beige not penalised).
Identity: Confirmed as the complex — point-in-footprint, polygon overlap 1.00; footprint merges No.7, Nos.4-6 and support buildings, internal split inferred.
