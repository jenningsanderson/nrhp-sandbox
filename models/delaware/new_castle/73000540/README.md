---
nrhp_ref: '73000540'
name: Clearfield Farm
state: delaware
county: new_castle
city: Smyrna
address: SR 485, 1.5 mi. N of Smyrna Landing
gers_id: d96d8959-157a-40fb-8056-1ed9df216ebc
overture_version: 2
status: finished
lon: -75.60146205555556
lat: 39.328907655555554
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000540.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000540.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000540
anchor:
  lon: -75.60146205555556
  lat: 39.328907655555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000954ca9a67fe652c0edf6b41e19aa4340603f1fc07de652c07e33d6a315aa434008b53a947ce652c000b0952b17aa4340a8a6c9317ee652c0ff7513211aaa4340ea25c6327de652c0ce8f1a6e1baa434031009efe7de652c0f1d58ee21caa43405a34f8567fe652c0bdf616201baa434072d586d47ee652c09f6dda311aaa4340954ca9a67fe652c0edf6b41e19aa4340
  bbox:
  - -75.6015412
  - 39.3287854
  - -75.6013537
  - 39.3290065
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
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

# 73000540 — Clearfield Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Text Sec.7 + Photos pp.1-2 viewed. 'four-bay, two-story plus attic structure, one room deep. A lower wing continues the axis of the main body, and is joined to a cross-axis rear wing'; west front Flemish bond, belt course, beveled water course; entry 'north center bay' with rectangular light + 'simple pedimented portico'; 'roof is symmetrically balanced with two dormers and two chimneys which occur at the north and south walls'; 'north and south facades are stuccoed and lack fenestration on the two main floors'; rear east 3 bays, one dormer. Photos: white-painted brick, blank stucco gable ends with small attic window, tall end chimneys, lower white wing with chimney and row of small windows.

## Match decision

Top candidate accepted: exact name 'Clearfield Farm', dist 2.2 m, score 62.8, 178.8 m2 = main + lower/cross wing in one L footprint.
Chosen GERS d96d8959-157a-40fb-8056-1ed9df216ebc v2, score 62.8, dist 2.2 m,
area 178.8 m2, Overture height 3.268437385559082, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Clearfield Farm', evidence ['dist 2.2m', "name-sim 1.00 'Clearfield Farm'"]. NRHP point [-75.60132782499994, 39.32883233200005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60146205555556, 39.328907655555554), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u[-3.2,11.9] v[-7.0,0.9] (u=NW-to-SE axis, front v- side), gable axis u; lower/cross wing u[-7.4,-1.3] v[-1.4,7.6] pale, gable axis u, joined at NW/rear corner.

1. Massing (stage-1): footprint-rooted volumes and roof forms per evidence above.
2. Openings/features (stage-2): doors/windows/bays per Section 7 and photos.
3. Materials/refinement (stage-3 = candidate): palette/texture (brick), bands,
   chimneys/dormers/porch detail as documented.

Heights: eave 6.4 m, total 9.8 m. Main eave 6.4/ridge 9.8 m (2 story + attic, tall gable chimneys Photos pp.1-2), wing eave 4.2/ridge 6.8; Overture height 3.27 m is far below ridge, not used.
Uncertainties: Wing split between lower-axis and cross-axis parts simplified to one pale wing block filling footprint NW arm; compass labels rotated ~45 deg vs footprint; rear window sizes varied per text, approximated; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 (fix round NF9)
Judge HELD (3.3): lower/cross wing simplified to one tall square pale
block with wrong-reading roof axis vs Photo p.2's lower wing and
cross-axis gable.
Fix: wing split per Sec.7 into a lower wing continuing the main axis
(u[-7.4,-1.3] v[-1.4,2.2], ridge along u as the main block, small-
window row on its long face) joined to a cross-axis rear wing
(u[-7.4,-1.3] v[2.2,7.6], ridge along v, gable end at the rear with
small windows, door and attic window per Photo p.2); both lowered
eave 4.2->3.5 m, ridges 6.8->5.1/5.3 m; wing chimney moved onto the
cross-axis ridge; shed link lowered. Split at v=2.2 inferred from
Sec.7 + Photo p.2 within the footprint arm. Palette: white-painted
brick WALL [0.88,0.86,0.80] with wall baseColorFactor set
(lightened texture, no double-darkening) vs cream wing trim.
Regression: four front bays, blank stucco gable ends with small attic
window, two front + one rear dormers, tall end chimneys, belt/water
courses, pedimented portico, footprint/GERS/anchor unchanged.
Rendered with pipeline/render_gltf_png.py and viewed vs Photos
pp.1-2: wing now a low subordinate volume with cross-axis gable
behind the main block. candidate.gltf rebuilt no-args, copied
byte-identical to rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge NJ11 — 73000540
Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Lower/cross wing is simplified to one tall square pale block with wrong-reading roof axis versus Photo p.2's lower wing and cross-axis gable.
footprintProblem: none
Identity confidence: High — exact name, 2.2 m distance, L footprint = main + wing.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: four-bay main, blank stucco gable ends and tall end chimneys match Photos, wing too blocky/tall. Openings: four front bays, entry, rear three bays, blank gables with small attic window and wing small-window row coded; render dormers/chimney appear misplaced on gable slope. Features: two front dormers, one rear, belt/water courses, pedimented portico present but small. Materials: white-painted brick/pale wing correct. Footprint: L filled, but lower-axis + cross-axis wing merged into one arm.
Separate critical judge; did not sculpt. Compared README/sculpt.py, cached nomination text/photos (cache-NC9), and render in judge-scratch-NJ11/73000540.png. Pass bar mean>=3.5, no category <3, footprint>=3.

# Re-judge NR10 — 73000540 (stage-5)
Re-judge scores: 4.0/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Dormer faces render blank pale squares on the roof slope and the lower/cross wing split at v=2.2 is inferred, with wing small windows barely legible.
footprintProblem: none
Identity confidence: High — exact name, 2.2 m distance, L footprint = main + wing.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 fix verified in render judge-scratch-NR10/73000540.png vs Photos pp.1-2 (cache-NC9): wing split into lower axis wing + cross-axis rear wing (ridge along v, rear gable), both lowered eave 3.5/ridges 5.1-5.3, wing chimney on cross ridge — now a low subordinate volume as in Photo p.2, no longer one tall square block. No regression: four front bays/entry, blank stucco gable ends with small attic window, two front + one rear dormers, tall end chimneys, belt/water courses, pedimented portico retained. Materials on palette/baseColorFactor, renderer beige not penalised: wall white-painted brick [0.88,0.86,0.80], cream trim wing, roof [0.32,0.30,0.30] — both phases white in photos, little differentiation needed. Footprint L filled; wing split inferred within arm keeps fit at 3.0. candidate.gltf byte-identical to rounds/stage-5.gltf. Separate judge; did not sculpt/fix. Pass bar mean>=3.5, none<3, footprint>=3 — met exactly.
