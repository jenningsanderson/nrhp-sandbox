---
nrhp_ref: '83002347'
name: Gregg, Edward M., Farm
state: idaho
county: jerome
city: Jerome
address: SE of Jerome
gers_id: 23669f4c-8921-4272-9823-ab4992543b06
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.501380325
lat: 42.68033005
eave_height_m: 2.9
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002347.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002347.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002347
sculpt: sculpt.py
anchor:
  lon: -114.501380325
  lat: 42.68033005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000019b3806415a05cc08f842282165745406bd619df17a05cc0834c3272165745409b5ab6d617a05cc0deb7109a135745407ed7b15b15a05cc0eaef00aa1357454019b3806415a05cc08f84228216574540
  bbox:
  - -114.501457
  - 42.6802857
  - -114.5013036
  - 42.6803744
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002347 — Gregg, Edward M., Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Gregg Farm five contributing buildings: one-story house approx 37x29ft truncated pyramidal roof close eaves, 8ft shed frame/cinderblock rear addition, enclosed inset porch approx 8x14ft southeast corner, relieving arches over windows, double-hung sash; bunk house 15x20ft gable; well house 11x12ft gable windmill; barn 37x41ft flared gambrel stone lower walls; chicken house/garage shed/gable. Photos: house southeast, bunk southwest, barn west, chicken/garage west. Modelled building is the house only.

## Match decision

Farm complex: chosen 119m2/12.4x9.6m at 17.3m converges with documented 11.3x8.8m house plus rear addition; barn candidate 138m2 tall outline and bunk/well 50m2 nearest not modelled, so one-of-several. Chosen 23669f4c-8921-4272-9823-ab4992543b06 v4 score 22.7, dist 17.3 m,
area 118.9 m2. Anchor = footprint ring vertex-mean (-114.5013803, 42.6803300),
never the NRHP point (-114.50130754099996, 42.68013131500004).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 2.9 m / total 5.2 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Only the house is modelled from the five-building farm, and its enclosed southeast porch and rear addition render as blank cream blocks with no door.
footprintProblem: one-of-several

Section 7/photos: 37x29 ft house, truncated pyramidal roof, enclosed inset porch, 8 ft rear shed addition; bunk/well/barn/chicken house also contributing. Model captures truncated pyramid, stone walls and plain sash at house scale inside a convergent 119 m2 outline, but relieving arches and porch character are lost; mean is below the pass bar.

Fix round (stage-5): enclosed southeast porch fenestrated with door aligned to house door, rear addition given door/windows/band, relieving arches over front sash; one-of-several farm cap remains (house only in this outline); panelized.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Only the house of the five-building farm is modelled, and its porch/rear addition are flat cream blocks with relieving arches reading as plain lintels.
footprintProblem: one-of-several

Stage-5 fixes visible: enclosed southeast porch is fenestrated with a door aligned to the house door, rear addition has door/windows/band, and pale relieving-arch lintels sit over the front sash; truncated pyramidal roof and stone walls remain convincing at house scale. One-of-several is not itself a cap, but the mean remains below the 3.5 pass bar.

Fix round (stage-6): enclosed southeast porch and rear frame/cinderblock addition changed from flat cream trim to wall material, with vertical tongue-and-groove joint lines on the porch, block courses and a pale top band on the addition, openings retained; relieving arches rebuilt as true segmental profiles (curved top/soffit, legs beside frames, no rectangular lintel beneath, peak 2.80 m below eave) over front and side house windows. Candidate = rounds/stage-6.gltf; awaiting final re-judge.

## Final re-judge (stage-6)
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Only the house of the five-building farm is modelled, and the frame porch/rear addition now read as stone-textured volumes rather than tongue-and-groove siding and frame/cinderblock.
footprintProblem: one-of-several

Evidence: candidate byte-identical to rounds/stage-6.gltf (md5 cd1529b1351459aa0723c5ed01d73630). Z-buffered texture-aware front/back/ends/plan/iso renders confirm the stage-6 fixes: no blank cream porch/addition volumes remain (no trim triangle over 0.8 m2), vertical joint lines show on the enclosed southeast porch, block courses and pale top band on the rear addition, and true segmental relieving arches with legs sit below the eave over front and side sash. Truncated pyramidal roof, stone walls, chimney, porch door/window and addition door/windows are convincing and no stage-5 regression is visible. Held because the mean is below 3.5: arches/trim are pale and chunky against the rough stone arches in the photo, secondary-volume material identity is still wrong, and footprint fit remains one-of-several at house scale inside the 119 m2 outline.
