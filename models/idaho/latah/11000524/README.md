---
nrhp_ref: '11000524'
name: Troy Hospital
state: idaho
county: latah
city: Troy
address: 604 S. Main St.
gers_id: 6fb7f493-134a-43c2-8258-44298654adb8
overture_version: 2
status: finished
held_reason: null
lon: -116.76717264999999
lat: 46.735935925
eave_height_m: 5.7
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000524
  shpo_form: https://history.idaho.gov/wp-content/uploads/Troy_Hospital_11000524.pdf
sculpt: sculpt.py
anchor:
  lon: -116.76717264999999
  lat: 46.735935925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000daf8b8db1a315dc0bc163e6c335e47405893026619315dc0e182c712315e47408318e8da17315dc0a41c27e0325e4740057e9e5019315dc0ebf0c638355e4740daf8b8db1a315dc0bc163e6c335e4740
  bbox:
  - -116.7672643
  - 46.7358726
  - -116.767081
  - 46.7359992
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000524 — Troy Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1905 two-story vernacular Queen Anne house/hospital, main body 36x25ft, cross-gabled standing-seam roof, shingled upper/gables, lower asphalt siding resembling brick, painted red white trim, rock foundation, off-center enclosed entry with front-gabled roof (1936), large leaded-upper windows flanking, front-gabled dormer south + hipped dormer north, wide side gables with diamond accent, rear lean-to woodshed/laundry, brick + block chimneys, garage/carport separate. Photos 1-6 (SHPO form).

## Match decision

Nearest candidate 98m2 rotated rectangle matches documented 11x7.6m/84m2 body; rejected larger neighbouring houses SE/NW. Frame along Main St diagonal, facade SW. Chosen 6fb7f493-134a-43c2-8258-44298654adb8 v2, score 34.1, dist 5.9 m,
area 98.2 m2. Anchor = footprint ring vertex-mean (-116.76717264999999, 46.735935925),
never the NRHP point (-116.76709500199996, 46.73602141900005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -49 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 5.7 m / total 8.8 m from nomination form, documented
dimensions and photo proportion. Wall [0.52, 0.18, 0.14, 1], roof [0.6, 0.62, 0.64, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 3.20, largest discrepancy: enclosed front-gabled entry reduced to hood, diamond accent floating disc, cross-gable pyramidal): entry rebuilt as full enclosed vestibule (2.4m wide, walls to 3.3m, front gable to 4.9m, door + side window, corner boards, steps); diamond accents as seated lozenge stacks on both side gables (disc removed); cross-gable reduced to front slope with paired gable sash so roof no longer reads pyramidal; documented 36x25ft body inset in footprint; large leaded-upper windows flanking entry with leaded bar; front dormer with two narrow sash, north dormer, rear lean-to kept. Seated proud plain-sash openings; wall baseColorFactor over light clapboard texture. FOOTPRINTS/anchor unchanged, footprintProblem: none. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

## Judge reviews

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Enclosed front-gabled entry reduced to small hood and diamond gable accent is a floating pale disc; cross-gable roof reads pyramidal
footprintProblem: none

## Independent re-judge (stage-5 candidate)

Enclosed front-gabled vestibule with door/steps, seated diamond lozenges, paired side-gable sash, large flanking windows and dormers now read against the photos; cross-gable no longer reads as a plain pyramid and no regression seen.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: none blocking
footprintProblem: none
