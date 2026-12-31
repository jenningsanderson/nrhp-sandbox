---
nrhp_ref: '78000894'
name: Public School No. 29
state: delaware
county: new_castle
city: Hockessin
address: Valley Rd. and Old Lancaster Pike
gers_id: 82d855e7-fdcf-4885-8565-056f3334c84d
overture_version: 2
status: finished
lon: -75.70052188
lat: 39.78918006
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000894
anchor:
  lon: -75.70052188
  lat: 39.78918006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dae8f758d5ec52c0c7a64bb505e543405749bfd8d6ec52c0f8a6e9b303e543400468a55ad5ec52c088f7771101e54340526749dbd3ec52c058f7d91203e54340dae8f758d5ec52c0c7a64bb505e54340
  bbox:
  - -75.7006132
  - 39.7890951
  - -75.7004307
  - 39.7892367
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000894 — Public School No. 29

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Identity confidence: confident — exact name 'Public School No. 29', score 61.4, dist 3.6 m, area 123.7 m2. Chosen GERS 82d855e7-fdcf-4885-8565-056f3334c84d v2,
score 61.4, dist 3.6 m, area 123.7 m2,
Overture height 6.557668685913086, name 'Public School No. 29', evidence ['dist 3.6m', "name-sim 1.00 'Public School No. 29'"].
NRHP point [-75.70039072599997, 39.78916608600008] (never the anchor). Anchor = footprint ring
vertex-mean (-75.70052188, 39.78918006), unverified.

## Evidence

Text: "built in 1870 as a one-room schoolhouse with dimensions of approximately 36 feet by 29 feet"; second floor + "an eight foot brick extension was added to the west end... open, brick, arched portico"; "gable ends... wood sheathed in fish-scale shingles. Stick-style detailing forming a sunburst pattern is found at the peak"; "double archway supported centrally by an iron post fills two bays and the staircase the third bay"; 6/6 sash, shutters, stucco first floor/white paint, later exterior brick chimney east wall. Photos 1-3 viewed.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, cornices, porches,
   chimneys/dormers as documented; lettering not modelled.

Form modelled: Two-story white stucco/brick rectangle 11.8x10.4 m, steep shingled gable, NW three-bay gable facade with double-arch portico + iron post + stair window, sunburst rays, side 6/6 rhythms, east exterior chimney. Former bell tower not modelled (school-era only, absent photos).

Heights: eave 6.4 m, total 9.8 m (see sculpt.py
SPEC note for derivation).

## Uncertainties / footprint problems

Footprint slightly wider than 29 ft text width; SE gable openings inferred. Overture height 6.56 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised (candidate re-copied to stage-3 where noted).

## Stage 5 fix (judge NJ12 HELD 3.0/3.5/2.5/4.0/3.0=3.20)
Largest discrepancy addressed: flush dark arch panels replaced by a recessed open double-arch portico — front arcade at the facade with end piers, stepped arch spandrels with trim, central iron post, 2.4 m deep (the documented 8 ft west extension) to a back wall carrying the double door behind one arch and a window behind the other (Photos 1/3); enclosed stair bay remains the third facade bay. Related: plan reshaped toward the documented 44x29 ft within the footprint (12.2x8.6 m, was near-square 11.8x10.4 m), ridge 9.8->9.6 m so the roof no longer dominates; Stick sunburst rebuilt as a thin ray fan within the gable peak above the gable window (was sticks past the roofline); long-side bays reduced 4->3 per floor (Photo 2 eastern elevation) with documented shutters. Regression check: regular 6/6 sash rhythm, three-bay facade, silhouette longer/narrower as photographed. Rendered and viewed (incl. facade-side flip): open arches with post and recessed door, sunburst inside gable. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge — 78000894 Public School No. 29 (NJ12, separate critical judge)

Final scores: 3.0/3.5/2.5/4.0/3.0 = 3.20
Verdict: HELD
Largest discrepancy: The signature open double-arch portico is modelled as flush dark arch panels, not a recessed open portico with the door behind it.
footprintProblem: too-big

Identity confidence: confident — exact Overture name 'Public School No. 29', 3.6 m, area matches the 36x29 ft school plus 8 ft extension.
Justification: Massing/roof 3.0 — two-story gabled rectangle is right, but 11.8x10.4 m is near-square where text/photos give a longer, narrower building (about 44x29 ft), so the steep roof dominates. Openings/bays 3.5 — three-bay facade, stair window and regular side sash rhythms are present; side bays (4) may exceed the eastern elevation in Photo 2 and shutters are absent. Features 2.5 — iron post, arch band, east exterior chimney and sunburst are attempted, but the portico is not open/recessed and the sunburst rays read as sticks poking past the roofline. Materials/color 4.0 — white stucco/paint with dark shingled roof matches text and photos. Footprint fit 3.0 — area is right but the footprint is wider/shorter than the documented plan.

## Re-judge NR13 (separate judge, stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/4.0/3.5/4.0/3.0 = 3.60
Verdict: PASS
Largest discrepancy: Footprint polygon is still wider/shorter than the documented 44x29 ft plan, so the reshaped 12.2x8.6 m model sits imperfectly within it.
footprintProblem: too-big

Identity confidence: confident — exact Overture name 'Public School No. 29', 3.6 m, area matches 36x29 ft school plus 8 ft extension.
Justification: Massing/roof 3.5 — stage-5 plan lengthened/narrowed toward documented proportions and ridge lowered to 9.6 m; steep gable still dominates the facade view, as it does in Photo 1, but no longer reads near-square. Openings/bays 4.0 — three-bay gable facade (portico two bays + stair window), three 6/6 side bays per floor matching Photo 2, documented shutters added, gable window present; SE gable openings inferred. Features 3.5 — signature portico is now genuinely recessed/open (2.4 m deep, end piers, central iron post, double door and window in back wall, verified in facade-side render), Stick sunburst is a ray fan inside the gable peak above the gable window, east exterior chimney retained; arch spandrels read stepped/scalloped and fish-scale shingles/stained glass are not distinctly rendered. Materials/color 4.0 — palette white stucco [0.88,0.85,0.78] with stucco texture, dark shingled roof [0.30,0.29,0.28], dark accent shutters/post, matching text/photos. Footprint fit 3.0 — area right, polygon proportions still off. Regression check: regular sash rhythm and three-bay facade preserved, silhouette improved.
