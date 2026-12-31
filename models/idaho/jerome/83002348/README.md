---
nrhp_ref: '83002348'
name: Graves, Lulu, Farm
state: idaho
county: jerome
city: Jerome
address: NW of Jerome
gers_id: 68ad5954-0769-409b-a249-ca2d6d80e321
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.53844
lat: 42.7595235
eave_height_m: 3.1
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002348
sculpt: sculpt.py
anchor:
  lon: -114.53844
  lat: 42.7595235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008fe21c7574a25cc0488b3386396145404c8bfa2477a25cc0488b3386396145404c8bfa2477a25cc0d87f9d9b366145408fe21c7574a25cc0d87f9d9b366145408fe21c7574a25cc0488b338639614540
  bbox:
  - -114.538522
  - 42.759479
  - -114.538358
  - 42.759568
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

# 83002348 — Graves, Lulu, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Graves Farm three buildings: nearly-square 1.5-story house gable roof extending over full front porch east exposure, rock porch columns/walls, centered concrete steps lava side walls, centered shed dormer front decorative shingles, frame gables, centered door flanked by pairs six-over-one sash, wide concrete lintels, exposed rafters, frame south addition; poultry house 45x36ft 8ft rock walls metal roof; loafing shed 27x60ft 6ft walls lean-to open south. Photos: house east, cattle shed south, poultry east. Modelled building is the house only.

## Match decision

Chosen 132m2/13.4x9.8m at 22.3m is the only candidate near the farm point; house identity within the three-building complex is assumptive, so one-of-several. Chosen 68ad5954-0769-409b-a249-ca2d6d80e321 v4 score 17.7, dist 22.3 m,
area 131.9 m2. Anchor = footprint ring vertex-mean (-114.5384400, 42.7595235),
never the NRHP point (-114.53845480899997, 42.759277342000075).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 3.1 m / total 6.2 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.36, 0.3, 0.26, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture stone; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: The centred shed dormer with decorative shingles — the house's signature front feature in the east photo — is absent, and the full front porch is an open perforated frame.
footprintProblem: one-of-several

Section 7/photos: nearly-square 1.5-story house, gable extending over full east porch with rock columns/walls, centred dormer, door flanked by paired six-over-one sash, frame south addition, plus poultry house and loafing shed. Model has gable/porch massing and steps but single front windows, no dormer and no south addition; only the house of three buildings is shown.

Fix round (stage-5): house reoriented to documented east front: full east porch under extended slope with rock piers/low walls/centre steps, centred shed dormer on east slope at eave line with paired windows and shingle face, paired front sash, frame south addition; one-of-several cap remains; panelized.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Only the house of three farm buildings is modelled, and the centred dormer is minimal with no distinct decorative-shingle face.
footprintProblem: one-of-several

Stage-5 fixes visible: house reoriented to the documented east front with full porch under the extended slope, rock piers/low walls and centre steps, centred shed dormer with paired windows, paired front sash flanking the door, and frame south addition. No regression seen; one-of-several is not itself a cap, but simplified dormer/gables keep the mean below the pass bar.

Fix round (stage-6): centred shed dormer enlarged (3.9 m wide, face to 4.9 m) with wall-material decorative-shingle face and cheeks (dark shingle courses) and three sash as in the east photo; frame gables changed from cream trim to wall material with matching shingle courses; frame south addition and porch deck changed from cream trim to wall material, addition with horizontal siding courses, openings retained. Candidate = rounds/stage-6.gltf; awaiting final re-judge.

## Final re-judge (stage-6)
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Only the house of the three-building farm is modelled, and the frame gables, dormer shingles and frame south addition read as stone texture rather than decorative composition shingles/siding.
footprintProblem: one-of-several

Evidence: candidate byte-identical to rounds/stage-6.gltf (md5 bf8be65d91399679fdb7c4bae1b07b84). Z-buffered texture-aware front/back/ends/plan/iso renders confirm the stage-6 fixes: centred shed dormer enlarged with three sash and wall-material face/cheeks with shingle courses, frame gables and south addition/porch deck no longer blank cream (no trim triangle over 0.8 m2), siding courses on the addition, paired front sash flanking the centred door, rock porch piers/low walls and centre steps retained with no stage-5 regression. Held because the mean is below 3.5: the dormer face is a narrow strip largely flush with the roof slope, porch columns blend into the facade in the east elevation, exposed rafters and wide concrete lintels are only token trim, secondary-volume material identity is still stone, and footprint fit remains one-of-several inside the 132 m2 outline.
