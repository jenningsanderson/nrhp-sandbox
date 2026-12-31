---
nrhp_ref: '01001172'
name: Tubercular Cabin
state: arizona
county: maricopa
city: Cave Creek
address: 6140 Skyline Dr.
gers_id: e0958177-5b76-4b82-84dd-090b318042b5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94862602
lat: 33.8290427
eave_height_m: 2.4
total_height_m: 3.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001172
sculpt: sculpt.py
anchor:
  lon: -111.94862602
  lat: 33.8290427
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000024466d3b6fc5bc01430702f1fea404025a71bcdb6fc5bc01598045e1cea4040a36f777bb5fc5bc0e61368661cea40404a6c2d82b5fc5bc0e4abd3371fea4040024466d3b6fc5bc01430702f1fea4040
  bbox:
  - -111.9486588
  - 33.8289907
  - -111.9485768
  - 33.8290777
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001172 — Tubercular Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1919/20 one-room tubercular cabin 10ft2x12ft2, vertical bead siding, gabled roll roof, canvas awning sashes three sides, louvered door, on slab at Cave Creek Museum NW corner. Photos insufficient in render; text detailed.

## Match decision

Chosen GERS `e0958177-5b76-4b82-84dd-090b318042b5` v4, score 6.1, dist 33.9 m,
area 70.7 m², margin vs next listed candidate -26.7.
nearest 518m2 museum complex rejected as merged; 71m2 west footprint is only small structure, modelled block shrunk to documented cabin size centred on it; identity_held.
Anchor = footprint ring vertex-mean (-111.94862602, 33.8290427), never the NRHP point
(-111.94822694399994, 33.82916608600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): canvas awning sashes (sloped pale panels, valances, slim supports) over E/W/N windows; louver slats on door; TEXTURE clapboard for vertical bead siding. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 2.4 m / total 3.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.76, 0.68, 0.56, 1], roof [0.28, 0.27, 0.26, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture clapboard. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 01001172 Tubercular Cabin

Scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged/small-structure footprint shrunk to cabin size; canvas awning sashes missing
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

One-room gabled cabin on slab with louvered door and large sashes on three sides matches documented size/form. Defining canvas awnings are only thin trim strips, bead siding not readable, openings bowtie. Palette from sculpt.py/README: tan siding, dark roll roof, dark glass; TEXTURE=stucco is wrong for vertical bead siding.

Regression/detail: no floating openings, gable roof intact, no accent-black misuse, no unevidenced chimney/dormer/signage, no porch expected. Footprint 2 (<3): museum-complex merged footprint rejected and 70.7 m2 small structure shrunk/centred, score 6.1 at 33.9 m, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: merged/small-structure footprint shrunk to cabin size; canvas awnings oversized as ground-supported sails
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Canvas awning sashes now present on three sides with valances and louvered door slats, per Section 7 (awning sashes covered with canvas on three sides, louvered door), but panels are oversized triangular sails on ground-length supports, reading as porch roofs rather than window sashes. Palette/texture: tan siding (TEXTURE=clapboard for bead siding), dark roll roof, dark glass. Regression/detail: gable intact, no floating openings, no unevidenced chimney/signage; merged identity cap unchanged at footprint 2.
