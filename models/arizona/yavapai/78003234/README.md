---
nrhp_ref: '78003234'
name: Head House
state: arizona
county: yavapai
city: Prescott
address: 309 E. Gurley
gers_id: 09130667-ae54-435f-88c1-0ab30be042e3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.4656238
lat: 34.54165082
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003234
sculpt: sculpt.py
anchor:
  lon: -112.4656238
  lat: 34.54165082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f05af8b0cd1d5cc069b74c3c56454140baff7ee7cd1d5cc0aaee91cd55454140a3bdb0ebcd1d5cc0418cc69052454140e0fb766dca1d5cc08852318452454140575d876aca1d5cc0fe7c5bb0544541407353b93fcd1d5cc08d3743bb544541401434773ecd1d5cc045b357c4554541407381cb63cd1d5cc02dfbbf3456454140f05af8b0cd1d5cc069b74c3c56454140
  bbox:
  - -112.4656934
  - 34.5415807
  - -112.4654795
  - 34.5416942
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003234 — Head House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge; stage-5 fix candidate (see Model section). Judge scores in JUDGE.md are pre-fix.

## Evidence (nomination text read; Photos PDF viewed)

Shingle Style influence, 1.5-story wood frame irregular massing, rectangular plan 35ft deep x 40ft wide porch included, gambrel roof over upper story, shed roof over one-story rear portion, shingled gables/original roof, horizontal siding elsewhere, second-story rectangular bay windows and dormers. Photo viewed: gambrel front, dormers, chimney, bay windows. Evidence quality: Arizona State Historic Property Inventory form (short physical description, no separate Section 7) plus one B&W nomination photo sheet viewed; colours therefore inferred from material descriptions (white/cream clapboard or stucco, red brick, stone, dark shingle roofs), not from colour photography. Mapillary not used — NPS text/photos sufficient for form; identity gaps flagged below.

## Match decision

Chosen 09130667 (score 27.5, dist 12.5m, area 160.5m2, corner footprint with NW protrusion, south side E Gurley = odd 309 at Alarcon corner). Duplicate with Gage/Murphy 105 S Alarcon resolved: corner/north-frontage footprint to Head, larger southern footprint 566cc23a to Gage. identity_held both; footprint wider (19.6m) than 40ft nomination width. Chosen GERS `09130667-ae54-435f-88c1-0ab30be042e3` v1, score 27.5, dist 12.5 m, area 160.5 m², sources OpenStreetMap. Next candidate 566cc23a-e110-4abe-be87-dc5cc22b69fc score 15.5 dist 24.5m area 304.9m2.
Anchor = footprint ring vertex-mean (-112.46562380, 34.54165082), never the NRHP point (-112.46574312899997, 34.54179462700006).
Frame W=19.61 m (front) x D=12.55 m (depth), front at +v, ANG=0°.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof form per nomination/photo (see sculpt.py stage-1 comments); cross-gables/turrets/towers modelled as separate legible masses where documented, not collapsed into the main roof.
2. Openings/features: bay rhythm, doors/windows placed on the modelled main/porch walls inset from the footprint bbox where a porch strip occupies the front; defining features (porch, turret, tower, dormers, solarium, pilasters, quoins, Gothic/Palladian windows) as documented. Chimneys/dormers only where text or photo evidences them.
3. Refinement: porch columns/rails/roofs attached to front walls, bands/string courses, steps, signage bands without lettering.

Palette WALL=[0.9, 0.86, 0.78, 1] ROOF=[0.44, 0.36, 0.3, 1] ACCENT=[0.16, 0.2, 0.24, 1] texture=clapboard — material-based, not generic tan. Heights eave 3.8 m / total 7.6 m from nomination stories/form and photo proportion.
Gaps/inference: unseen elevations follow documented rhythm; exact window counts on side/rear elevations, colour shades, and any feature position not fixed by the single photo are inference, flagged here and in held_reason. Identity confidence is as stated in the match decision.

Stage 5 fix (awaiting re-judge): modelled block shrunk to documented 40x35ft incl porch (12.2x10.7m); gambrel upper storey as inset walls + steep shed lower planes + shallow gable; two projecting second-storey front bays; floating side/front windows removed — every opening now on a modelled wall segment. Duplicate-GERS identity still held.

## Judge reviews

# Judge — 78003234 Head House (Yavapai, Arizona)

Independent judge (did not sculpt), tranche az5-1. Evidence: nomination Text + Photos PDFs from cache-az5-1 (Arizona State Historic Property Inventory form, short physical description, one B&W photo sheet; colours inferred from materials, not colour photography). Candidate rendered with pipeline/render_gltf_png.py plus an opposite-corner render so front and rear/side elevations were both inspected. Note: the render ignores the wall baseColorTexture, so walls appear tan in renders; materials scored from sculpt.py palette/texture, not render colour. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 2.5/2/2.5/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: gambrel upper roof and second-story bay windows do not read, and one window floats detached beside the house
footprintProblem: too-big

## Critique
Nomination/photo: 1.5-story irregular, 35ft deep x 40ft wide incl. porch, gambrel roof over upper story, shed roof over rear one-story part, shingled gables, horizontal siding, second-story rectangular bays and dormers; photo shows gambrel front, dormers, chimney, bays. Render is a steep gable + low shed mass with sparse openings, weak bays, and a clearly detached floating window in the standard render — a placement defect. Footprint width 19.6m vs 12.2m nomination width; identity_held duplicate-corner assignment.

## Regression / detail check
Chimney/dormer evidenced, but floating window is a regression-class defect; bay windows must project regularly, not as isolated panes.


## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination physical description (Arizona State Historic Property Inventory form, no separate Section 7) + B&W photo from cache-az5-1; candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered standard + opposite-corner and compared with rounds/stage-3.gltf in both views. Renderer is tan/texture-blind (wall baseColorTexture ignored), so materials scored from sculpt.py palette/README texture. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: gambrel upper storey and second-storey bays read as irregular triangulated planes; footprint wide with duplicate-GERS identity unresolved
footprintProblem: too-big

### Critique
Fix partially verified: block shrunk to documented 40x35ft incl. porch, gambrel attempted as inset walls/steep shed planes/shallow gable, two projecting second-storey bays added, and the stage-3 floating window is gone in both corner views. Horizontal-siding palette (0.90/0.86/0.78, clapboard) with shingled gambrel/gables matches nomination. But gambrel/bay geometry triangulates into irregular bowtie windows and crossed roof planes, dormers are weak, and openings are sparse. Footprint width 19.6m vs 12.2m nomination width plus duplicate-corner identity caps footprint at 2.5.

### Regression / detail check
Regression/detail: floating-opening defect fixed and chimney retained; no invented turret/signage. However window/bay regularity regressed in legibility vs a clean rectangular bay - complexity is evidenced (gambrel/oriels) but its execution is irregular, which caps openings at 2.5.
