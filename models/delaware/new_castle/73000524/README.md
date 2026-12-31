---
nrhp_ref: '73000524'
name: Stonum
state: delaware
county: new_castle
city: New Castle
address: 9th and Washington Sts.
gers_id: 168a51d0-a1d5-47b3-84ac-baebe550f0ae
overture_version: 2
status: finished
lon: -75.57652554285714
lat: 39.6603449
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000524
anchor:
  lon: -75.57652554285714
  lat: 39.6603449
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001a14724ae5e452c057f43dd983d44340e5620cace3e452c038bbb54c86d44340b49080d1e5e452c025ce8aa889d443407ed3aa4ce7e452c0e42cec6987d443404936b286e6e452c05c07623486d44340b4a4eda9e6e452c0bbe188ff85d443401a14724ae5e452c057f43dd983d44340
  bbox:
  - -75.5766174
  - 39.6602737
  - -75.576396
  - 39.660451
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000524 — Stonum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: oldest portion 'to the right-rear which is now occupied by the kitchen, dates from around 1730'; 'Two and one-half stories with a four-bay facade, the plan was basically L-shaped'; 'In 1850, a room was added in the northwest corner, in the crook of the L'; 'Most of the original brick superstructure has been stuccoed and painted yellow, the roofs are of sheet metal, and there is a large cinder-block front porch which was added in the 1920s'; 'wooden cornice with its modillion course, and the exceptionally high 9 over 9 windows of the facade'. Photos viewed: four-bay front with full-width porch on stone/cinder-block piers, tall shuttered windows, dormer in front roof slope, large chimney at gable, deep side elevation.

## Match decision

Top candidate chosen: exact name, point-in-footprint, polygon-overlap 1.00, score 145. Identity confident. Footprint decomposed as main front block plus rear wing (L plan); front porch in photos projects beyond the footprint outline and is modelled projecting from the SE front face, flagged here.

Chosen GERS 168a51d0-a1d5-47b3-84ac-baebe550f0ae v2, score 145.0, dist 0.0 m,
area 184.9 m2, Overture height 4.353606224060059, name 'Stonum',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Stonum'"]. NRHP point [-75.57657972068877, 39.660361505965966] (never the anchor).
Anchor = footprint ring vertex-mean (-75.57652554285714, 39.6603449), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main block u-3.7..8.2 v-7.6..2.8, rear wing u-2.7..8.2 v2.8..8.5, both 2.5-story gabled axis u (ridge parallel to front facade, dormer in front slope per photos); full-width front porch on piers, front dormer, modillion cornice band, end chimneys, tall 9-over-9 sash with dark shutters (accent).

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 6.8 m, total 9.8 m. Eave 6.8 m, ridge 9.8 m (2.5 stories) from photos; Overture height 4.35 m/floors 2 not used as total.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

## Judge reviews

# Judge review — 73000524 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000524-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.80
Verdict: PASS
Largest discrepancy: Dark shutters on the tall 9-over-9 facade windows are not distinguished from the glazing.
footprintProblem: none

## Justification
Massing/roof 4.0: 2.5-story four-bay main block, L-plan rear wing, gable roofs, front-slope dormer and full-width porch match text/photos. Openings/bays 4.0: four regular tall bays with door second from one end, regular side/rear sash. Features 3.5: cinder-block porch on square piers, modillion cornice band, dormer and end chimneys present; shutter/trim detail simplified. Materials/color 3.5: yellow stucco rendered tan, grey sheet-metal roof plausible. Footprint fit 4.0: exact name, point-in-footprint, polygon overlap 1.00; porch projection beyond outline is documented in photos and flagged.

Identity confidence: high — exact name 'Stonum', point-in-footprint, score 145.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
