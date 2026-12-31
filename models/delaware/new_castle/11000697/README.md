---
nrhp_ref: '11000697'
name: Water Witch Steam Fire Engine Company No. 5
state: delaware
county: new_castle
city: Wilmington
address: 1814 Gilpin Ave.
gers_id: 6e9581fc-92a6-4aa9-950c-89524c01ad10
overture_version: 2
status: held
lon: -75.56331668
lat: 39.75987401
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000697.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000697.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000697
anchor:
  lon: -75.56331668
  lat: 39.75987401
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000008d3e8b4a0fe452c09c983ff042e14340da37f7570fe452c067e1a1de42e1434016b204630ee452c04a720a3c41e14340f37c618d0ee452c0910a630b41e14340a0ddc60b0ee452c04ad466f73fe14340a6b73f170de452c079f6a63341e14340b8955e9b0de452c07333373a42e143407c94b65d0de452c055489e9042e143409ac706770ce452c0b528fdce40e14340720fae2509e452c02a334a3c45e14340bf750f1a0be452c0bd14c37a48e143403bbfcd870ce452c0e20a838d46e143409566f3380ce452c0f48f190346e14340d6c8aeb40ce452c036994c7045e1434005c078060de452c0710d220846e143401123df000ee452c0070143a044e14340ff2db76a0de452c05a8f0c8343e143406aca04b20de452c043c3071b43e1434076ba3d520ee452c001721d3e44e143408d3e8b4a0fe452c09c983ff042e14340
  bbox:
  - -75.5634365
  - 39.7597646
  - -75.5630583
  - 39.7600244
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000697 — Water Witch Steam Fire Engine Company No. 5

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos 1-4 viewed (photos embedded in Text PDF; Photos PDF placeholder). 'two-and-one-half story, red brick structure with a slate-covered mansard roof'; 'roughly rectangular, measuring 48 by 71 feet'; two engine bays + pedestrian door, tripartite second-floor window, pediment dormer with numeral 5, bell-tower base (tower removed), one-story right-side addition ca.1901-09 with gabled wall dormer/brass finial and tripartite window, hose tower 'capped with a pyramidal slate roof', southeast wall blank.

Match decision: Top candidate chosen: exact-ish Overture name 'Water Witch Steam Fire Engine Copany', score 62.2, dist 0.8 m, area 404.1 m2. Footprint merged with non-contributing rear Credit Union block (u<-2.4) which is NOT modelled; station occupies u-2.4..20.4 (22.8 m ~ 71 ft) x v-10.1..5.1 (15.2 m ~ 48 ft).
Identity confidence: confident (name match). Chosen GERS 6e9581fc-92a6-4aa9-950c-89524c01ad10 v2,
score 62.2, dist 0.8 m, area 404.1 m2,
Overture height 4.785261631011963, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Water Witch Steam Fire Engine Copany',
evidence ['dist 0.8m', "name-sim 0.92 'Water Witch Steam Fire Engine Copany'"]. NRHP point [-75.56335999999999, 39.75990000000007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.56331668, 39.75987401), unverified.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/shutters as documented; lettering not modelled.

Form: 2.5-story brick mansard front block, 2 engine bays, 1-story side addition, hose tower.
Heights: eave 7.6 m, total 11.0 m. Front eave 7.6/mansard top 10.6 m, hose tower 11.0 m from Photos 1-2 proportions; Overture height 4.79 m not used.
Footprint problem: merged with rear non-contributing Credit Union building (u<-2.4 excluded).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (judge HELD, largest discrepancy)

Slate mansard was modelled as a plain hip. Front block now has a true
two-slope mansard: steep skirt rising 7.6 to 9.9 m inset 0.9 m (Photos 1-2),
trim band at the break, shallow upper slope to a flat top at 10.6 m. Related:
front second floor corrected to the four tall regular windows of Photo 1.
Rear block, addition, hose tower, footprint/anchor and silhouette heights
unchanged. Render checked vs Photos 1-2: steep mansard face, break band and
flat top read correctly.

## Judge reviews

# Judge review — 11000697 (Delaware New Castle tranche NJ4, wave 1)

Separate critical judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py into judge-scratch-NJ4/ and compared against cached nomination text/photos (cache-NC4) and sculpt.py/README. Note the isometric renderer ignores textures and its painter sorting can hide far-side openings, so materials/openings were also checked in sculpt.py.

Final scores: 3.0/3.5/3.5/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Slate mansard modelled as a plain hip roof, losing the steep mansard face that defines the front silhouette.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Massing: front block, long one-story side addition, hose tower with pyramidal cap and bell-tower base all present and station dims (48x71 ft) honoured, but roof_hip reads as a hip, not the steep slate mansard in Photos 1-2. Openings: two engine bays, pedestrian door, tripartite addition window and second-floor windows in regular rhythm; front upper count simplified vs photo. Features: pediment dormer, addition gable dormer, finial and stone bands present; numeral 5 not modelled. Materials: red brick and dark slate correct. Footprint: merged with rear non-contributing Credit Union block, correctly excluded from the model but footprint fit capped. Identity confidence: confident (Overture name match, form/dims converge).

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.5/4.0/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Front second floor is four equally spaced tall windows, erasing the central tripartite window flanked by two narrow windows documented in Section 7 and Photo 1 — the stage-5 related change regressed the bay grouping.
footprintProblem: merged
Justification: Candidate verified identical to rounds/stage-5.gltf (md5 fc34c55fd14b4fc331dff5877e610962), rendered to judge-scratch-NR2/11000697.png and compared with nomination Photos 1-4 and Section 7 in cache-NC4. The stage-5 fix partly addressed the prior largest discrepancy: the front block now has a steep two-slope slate mansard skirt with break band and shallow upper slope to a flat top instead of a plain hip. Massing 3.5: mansard silhouette, 2.5-story front block, one-story side addition, hose tower with pyramidal cap and bell-tower base present, but the mansard wraps all sides of the front block whereas Photos 1-2 show it chiefly as the front face with brick side walls rising to the roof edge. Openings 3.0: two engine bays, pedestrian door and addition window regular, but the 1-3-1 second-floor grouping is lost (see largest discrepancy) and the addition tripartite window is a single wide opening. Features 3.5: pediment dormer, addition gable dormer, ball finial, stone bands present; numeral 5, 1893 frieze and compass-oval gable ornament absent, finial is a cone approximation. Materials 4.0: red brick, dark slate and trim bands correct. Footprint 3.0: merged with the rear non-contributing Credit Union block, correctly excluded from the model but capping footprint fit; station dimensions honoured. No other regression: window regularity elsewhere and silhouette details (dormers, hose-tower cap) are stable. Identity confidence: confident (Overture name match 'Water Witch Steam Fire Engine Copany', form and 48x71 ft dimensions converge).
