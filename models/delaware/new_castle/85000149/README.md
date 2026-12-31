---
nrhp_ref: '85000149'
name: Delmarva Power and Light Building
state: delaware
county: new_castle
city: Wilmington
address: 600 N. Market St.
gers_id: 16d5bbba-bb69-4ff5-be4b-5d51066e1383
overture_version: 2
status: finished
lon: -75.54978088333333
lat: 39.741915983333335
eave_height_m: 13.6
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000149
anchor:
  lon: -75.54978088333333
  lat: 39.741915983333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b009c44634e352c09789c7eafbde4340cd4a49c535e352c087bab486f7de4340f49d04db2de352c06d5dc53df1de434043e55fcb2be352c04cd0155bf7de43407ecc62bd2ce352c075351e11f8de4340bf2e1e392de352c04cbca882f6de4340b009c44634e352c09789c7eafbde4340
  bbox:
  - -75.5501569
  - 39.7417371
  - -75.549548
  - 39.7420629
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000149 — Delmarva Power and Light Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1 massing, stage-2 openings, stage-3 materials/refinement (= candidate), pending independent judge; status held.

## Evidence
1932 Art Deco, 4 stories + 1954 5th-floor penthouse, L plan; Indiana limestone 1st floor, granite foundation/piers, central Market doorway with lightning-bolt transom, display windows, smaller corner windows; 6th St pilaster bands + display windows; floors 2-4 light brick, five triangular fluted limestone pilasters forming recessed central Market bay, corner piers with Deco capitals, 4/4 bronze double-hung; plain brick penthouse triple windows; flat roof parapet concrete cap; painted deep cream. Photos PDF NOT digitized - text only.

## Match decision
Top candidate, point-in-footprint score 90, dist 0, 833.9 m2 vs .22ac parcel; Overture name is current occupant Delaware College of Art and Design, height 13.65/floors 4 corroborates main block. L footprint u-29.2..17.4 v-13.8..10.1 with NE notch.
Chosen GERS 16d5bbba-bb69-4ff5-be4b-5d51066e1383; area(s) [833.9] m2, Overture height(s) [13.647857666015625]. Anchor = footprint ring vertex-mean (-75.54978088333333, 39.741915983333335), unverified. No Mapillary used.

## Model / stages / heights
1. Massing rooted in footprint (u depth ESE at -28°, v along front). 2. Openings/features per Section 7/photos. 3. Materials/trim/cornice refinement.
Heights eave 13.6 m, total 16.4 m from storeys/photo proportions (Overture height noted above where present).
Uncertainties: unseen/rear elevations follow documented rhythm; inferred internal splits (penthouse/wing/annex) labelled in sculpt.py; lettering/signage not modelled; curved storefronts/canopies approximated straight.

## Stage-5 fix (HELD, judge NJ26 3.1)
Massing refitted to the 833.9 m2 footprint: L of main block 41x17.3 m + east wing 5.4x23.8 m = ~838 m2 (was ~1,076 m2 bounding L); Market front 17.3 m vs 58 ft parcel frontage. Five triangular limestone pilasters (prisms with capital blocks) with projecting flanking bays leaving the central Market bay recessed; smooth limestone ground floor on all elevations vs light brick above, granite foundation; smaller setback penthouse (26x10 m) with triple windows on Market and Sixth St faces; upper-floor windows equalised in height (no compressed top floor), regular bays between pilasters. Candidate = rounds/stage-5.gltf (cmp verified), render checked; status remains held pending re-judge.

## Judge reviews

# Judge — 85000149 Delmarva Power and Light Building (separate critical judge NJ26)

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Rectangular L massing covers ~1,076 m2 against the 833.9 m2 footprint (+29%), so the Market front and penthouse are far too large.
footprintProblem: too-big

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity: confident — point-in-footprint, Overture name is the current occupant, height/floors corroborate; photos PDF not digitized, judged from nomination text. L-plan, 4 storeys plus setback penthouse, central door/display windows, Sixth Street display rhythm and regular upper windows are present. But the model fills the bounding L rather than the footprint polygon (parcel Market frontage is 58 ft, model front is 23.8 m), the penthouse spans most of the roof with windows only on the front, top-floor windows are compressed (11.6-13.2 m vs taller lower floors), and there are six flat pilaster boxes where the text specifies five triangular fluted limestone pilasters forming a recessed central bay — no recess is modelled. Materials palette: deep-cream/light-brick wall, cream trim and dark granite/bronze accent are plausible, but the Indiana-limestone first floor is not differentiated from the brick above except by a cap band; lightning-bolt transom is a plain dark panel. Fix footprint polygon/massing first, then five pilasters/recess and limestone ground floor.

## Re-judge NR23 (independent, stage-5; candidate.gltf cmp-identical to rounds/stage-5.gltf)
Re-judge scores: 4.0/3.5/3.5/3.5/4.5 = 3.8
Verdict: PASS
Largest discrepancy: Lightning-bolt transom is a plain dark panel and pilaster fluting/floral carving are only capital blocks; penthouse size/placement and rear fenestration are inferred (photos not digitized).
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity: confident — point-in-footprint, Overture name is current occupant, height/floors corroborate; judged from nomination text (Photos PDF not digitized). Stage-5 fixes verified, no regression: L massing now ~838 m2 (41x17.3 m main + 5.4x23.8 m wing) vs 833.9 m2 footprint, 17.3 m Market front vs 58 ft parcel; five triangular limestone pilaster prisms with capital blocks and projecting flanking bays recess the central bay; smooth limestone (trim) ground floor on all elevations vs light-brick wall above, granite accent foundation; smaller setback penthouse with triple windows on Market and Sixth Street faces; upper windows equalised in height. Materials scored from sculpt.py palette (wall deep-cream brick texture, trim limestone, dark granite/bronze accent), not the beige flat render; limestone/cream-brick contrast is weak. Remaining deductions: Market windows sit ~0.3 m proud of the recessed central wall, Sixth Street upper rhythm is generic-regular, corner Deco capitals are plain blocks.
