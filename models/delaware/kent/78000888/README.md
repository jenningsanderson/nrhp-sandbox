---
nrhp_ref: '78000888'
name: Cherbourg Round Barn
state: delaware
county: kent
city: Little Creek
address: SW of Little Creek off DE 9
gers_id: af226fb4-d78f-4331-a604-f7f72082360d
overture_version: 1
status: finished
lon: -75.45689153076923
lat: 39.15106952307693
eave_height_m: 6.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000888.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000888.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000888
anchor:
  lon: -75.45689153076923
  lat: 39.15106952307693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000cf4e61003cdd52c0a57911b7549343403b3366b73bdd52c0d425885f56934340cf4e61003cdd52c003d2fe0758934340c32adec83cdd52c0b576363f599343404c2256da3ddd52c0317e75b0599343409e7939ec3edd52c0b576363f59934340c8f54ab43fdd52c003d2fe07589343402771b1fd3fdd52c0d425885f56934340c8f54ab43fdd52c0a57911b7549343409e7939ec3edd52c08894b080539343404c2256da3ddd52c076cd9a0e53934340c32adec83cdd52c08894b08053934340cf4e61003cdd52c0a57911b754934340
  bbox:
  - -75.4570307
  - 39.1509722
  - -75.4567698
  - 39.1511746
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: dc646ed3-9b69-47b7-a141-8d1540b626dd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000888 — Cherbourg Round Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + Photos (2 exterior, 3 interior) viewed. Quote: 'circular building with a two-story, cast, reinforced concrete wall surmounted by a grand two-pitched conical frame roof'; 'wall is approximately 72 feet in diameter, with front and rear main entrances closed by green painted, wooden, double sliding doors. Two lesser access doors... at 90 degrees'; 'seventeen nine-pane casement windows' first floor, 'Six evenly spaced, six-pane casement windows' in loft wall; 'circular cupola with a conical roof'; composition shingles over wood; 'flanked by two sets of paired, cast concrete silos'. Photos: pale concrete drum, dark two-pitch cone, white cupola, big sliding door, domed silos flanking.

Match decision: Top candidate chosen: exact Overture name 'Cherbourg Round Barn', score 60.5, dist 4.5 m, area 379.2 m2, 12-gon outline 22.5 m across matching 72 ft diameter. Silos are outside this footprint and NOT modelled (flagged; no defensible silo footprint in candidates - neighbours are other farm buildings). Identity confident by exact name+round plan.

Chosen GERS af226fb4-d78f-4331-a604-f7f72082360d v1, score 60.5, dist 4.5 m, area 379.2 m2,
Overture height None, sources ['OpenStreetMap'], name 'Cherbourg Round Barn',
evidence ['dist 4.5m', "name-sim 1.00 'Cherbourg Round Barn'"]. NRHP point [-75.45707959699996, 39.15108769400007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.45689153076923, 39.15106952307693), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 6.5 m, total 15.2 m. Concrete wall eave 6.5 m (two stories), cone break ~11.0 m at 2/3 height, cupola top 15.2 m, from Photos proportions vs 22 m diameter; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

Final scores: 3.5/3.0/3.0/3.5/4.5 = 3.5
Verdict: PASS
Largest discrepancy: Paired concrete silos flanking the barn are omitted, and the cupola is a squat dark cone instead of a white drum with a shallow conical cap.
footprintProblem: none

Independent critical judge (KJ3), did not sculpt. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Compared candidate render and sculpt.py against nomination Text Sec. 7 and Photos #1-2 (cache-K4).

Justification: The circular two-story concrete drum, grand two-pitched conical roof with a shallower upper pitch, cantilevered plate/floor lip, green double sliding main doors, lesser doors at 90 degrees, and rings of casement windows make the building immediately identifiable, in pale concrete and dark shingle. Deductions: the roof pitches are straight frustums where the photos show a curved, bell-like lower pitch and a distinctly lighter shallow upper pitch; the white cupola drum and shallow cap are compressed and dark; first-floor casements are reduced by door skips below the documented seventeen and windows take the green accent color; and the flanking paired silos, a major part of the documented complex, are absent (flagged as outside the matched footprint, so this is scored under features/massing rather than footprint fit). Opening rhythm around the drum is regular with no regression.

Identity: Confident. Exact Overture name 'Cherbourg Round Barn', 12-gon outline 22.5 m across against the documented approximately 72 ft (21.9 m) diameter, 4.5 m from the NRHP point; the drum footprint itself is an excellent fit.

Note: rounds/stage-3.gltf refreshed to the judged candidate geometry (post-stage-3 render tweaks were judged; sculpt.py builds this final model).
