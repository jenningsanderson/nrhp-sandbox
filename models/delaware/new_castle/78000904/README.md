---
nrhp_ref: '78000904'
name: Hazel Glen
state: delaware
county: new_castle
city: Port Penn
address: W of Port Penn on DE 420
gers_id: 7bdeed32-827d-436a-ba7e-f7bec01c082c
overture_version: 2
status: finished
lon: -75.61537775
lat: 39.514452
eave_height_m: 10.5
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000904.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000904.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000904
anchor:
  lon: -75.61537775
  lat: 39.514452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ec2e505260e752c050e27327d8c14340bc900e0f61e752c07dca3159dcc14340f0694e5e64e752c04e7adff8dac1434009c6c1a563e752c0219221c7d6c14340ec2e505260e752c050e27327d8c14340
  bbox:
  - -75.615501
  - 39.514367
  - -75.615254
  - 39.514537
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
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
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000904 — Hazel Glen

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'The three-story structure has a five-bay facade. It is basically L-shaped in plan with a brick wing to the rear. There is a frame, enclosed porch attached to the east wall of the wing... The low hipped roof appears to be flat. It was originally surmounted by a cupola which became structurally unsound and was removed in the 1930's. The projecting eaves carry a simple box cornice... fenestration is very symmetrical... stone sills and lintels... two-over-two sash on the main block... front entry porch is three bays wide and one-story... flat roof supported by fluted Ionic columns.' Photos 1-3 viewed (north facade, northeast, south).

## Match decision

Top candidate accepted: score 37.7, dist 2.3 m, area 266.0 m2, no name; nearest by far (next 136 m). Rectangular footprint merges main block, rear wing and enclosed porches into one 18.3x14.7 m rectangle; internal split inferred from text/photos.
Chosen GERS 7bdeed32-827d-436a-ba7e-f7bec01c082c v2, score 37.7, dist 2.3 m,
area 266.0 m2, Overture height 5.5291666984558105, name None,
evidence ['dist 2.3m']. NRHP point [-75.61548912199999, 39.51438042800004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61537775, 39.514452), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: Three-story five-bay brick main block with low hip roof and box cornice, rear brick wing, three-story frame enclosed porch on east side, one-story three-bay Ionic-column entry porch on north facade, paired chimneys on east/west walls.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 10.5 m, total 11.6 m. Three-story brick main block eave 10.5 m, low hipped roof to 11.6 m (Photos 1-3; cupola removed 1930s, not modelled; Overture height 5.5 m is too low for 3 stories).

## Uncertainties

Main/wing/porch split within merged rectangle inferred; rear porch arrangement from Photo 3 only; shutters removed per text, not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

## Stage 5 fix (HELD, judge NJ15 largest discrepancy)
Symmetrical five-bay north facade restored: bays centred on main-block
centre u=-3.3 (spacing 2.32 m), five windows on each upper floor, four
ground-floor windows flanking a centred double door (t=0.5). Three-bay
Ionic entry porch recentred on the door/facade centre, spanning the
middle three bays with four columns; steps centred. Frame enclosed
porches changed from cream trim to dark siding colour (Photo 2).
Regression check: no added complexity; regular bay rhythm; silhouette
unchanged. `candidate.gltf` = `rounds/stage-5.gltf` (cmp-verified),
render checked. Pending independent re-judge; status remains held.

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000904 Hazel Glen
Final scores: 3.5/3.0/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The emphatically symmetrical five-bay north facade is modelled asymmetrically — four windows plus an off-centre door, with the entry porch not centred on the door.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Three-story brick main block, low hip roof, box cornice, rear wing, enclosed east/rear porches, Ionic entry porch and paired chimneys are all present and the quadrant split of the merged rectangle is a reasonable reading of the L-plan-plus-porches. But Photo 1 / Section 7 show a centred door flanked by two bays each side under a centred three-bay porch (four columns); the model puts the door at the right with no bay beyond it and only three porch columns, breaking the house's defining symmetry. Frame porches in cream trim also read too pale against the dark siding in Photo 2. Materials from palette/baseColor (brick WALL 0.52/0.30/0.24, dark roof; renderer beige not penalised). Cupola correctly omitted (removed 1930s).
Identity: Confirmed — nearest footprint by far (2.3 m, next 136 m) and the three-story five-bay brick block with enclosed porches matches Photos 1-3; the rectangle merges main block, wing and porches, so internal splits remain inferred.

# Re-judge NR15 (separate judge, did not sculpt/fix) — 78000904 Hazel Glen, stage-5
Re-judge scores: 3.5/4.0/4.0/4.0/3.0 = 3.7
Verdict: PASS
Largest discrepancy: Merged-rectangle quadrant split (main/wing/enclosed porches) remains inferred, with sparse side/rear elevations.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 fixes the NJ15 defect — symmetrical five-bay north facade, centred double door flanked by two bays each side, centred three-bay Ionic porch with four columns, dark frame enclosed porches matching Photo 2; render confirms three-story massing, low hip roofs, box cornice and paired chimneys, no regularity/silhouette regression. Materials from palette/baseColor (brick WALL 0.52/0.30/0.24, dark roof/porch siding; renderer beige not penalised). Cupola correctly omitted.
Identity: Confirmed — nearest footprint by far (2.3 m, next 136 m); footprint merges main block, rear wing and porches so internal splits are inferred, capping footprint fit at 3.0.
