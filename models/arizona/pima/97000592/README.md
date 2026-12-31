---
nrhp_ref: '97000592'
name: USDA Tucson Plant Materials Center
state: arizona
county: pima
city: Tucson
address: 3241 N. Romero Rd.
gers_id: d8f277d0-4996-495b-8a55-4f54a5d261dc
overture_version: 2
status: held
held_reason: 'identity_held: reassigned to Administration Building by documented dims'
lon: -111.00399433
lat: 32.26630311
eave_height_m: 4.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000592.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000592.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000592
sculpt: sculpt.py
anchor:
  lon: -111.00399433
  lat: 32.26630311
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d475f2333fc05bc03a4c457419224040787aa52c43c05bc0e74dea7019224040ae1a3a2c43c05bc02fbe688f17224040fd64315640c05bc0593d1691172240403205c65540c05bc01fbb0b9414224040b408201043c05bc0f53b5e9214224040eaa8b40f43c05bc0a39f5f4a132240407556b0323fc05bc061dee34c13224040d475f2333fc05bc03a4c457419224040
  bbox:
  - -111.0041
  - 32.2662137
  - -111.0038573
  - 32.2664018
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: reassigned to Administration Building by documented
    dims'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000592 — USDA Tucson Plant Materials Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. USDA Tucson Plant Materials Center Administration Building 1935, Pueblo Revival stuccoed adobe, U plan 70x75ft ells 20ft wide around rear courtyard, flat roof low parapet false vigas 3ft o.c., east front symmetrical three bays central stepped parapet, entrance courtyard low wall, steel casement windows 3x5ft pairs, central door with arbor; General Utility Building SW excluded.

## Match decision

REJECTED point-in 252.9m2 (12.6x21m = General Utility dims SW); chosen east candidate area 306.6m2 bbox 22.8x20.8m = documented 70x75ft Administration Building NE of utility; identity_held reassignment by size/position, score 24.3 dist 15.7m. Chosen GERS `d8f277d0-4996-495b-8a55-4f54a5d261dc` v2, score 24.3, dist 15.7 m,
area 306.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-111.00399433, 32.26630311), never the NRHP point (-111.00425953699994, 32.26623921700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.3×22.8 m modelled block on footprint axes
   (u at -90°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3.5/3/4/3, reassignment cap noted): entrance arbor and false vigas accent-black -> wood (roof) tone; symmetrical east front reinforced with entrance surround; rear wing windows added. Regression vs stage-3: U plan/courtyard notch, stepped parapet, three-bay front, pale flat roofs unchanged; no openings over courtyard.

Palette wall [0.86, 0.8, 0.68, 1] / roof [0.74, 0.7, 0.62, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 4.1 m / total 4.9 m — Eave 4.1m/total 4.9m: one story 10ft ceilings + parapet.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 97000592 USDA Tucson Plant Materials Center

Scores: 3.5/3.5/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: entrance arbor roof and false vigas are painted with the dark-glass accent (black), obscuring the symmetrical east front
footprintProblem: none

## Critique
Reassignment to the Administration Building by documented 70x75 ft dims, rejecting the General Utility footprint, capped at footprint 3. U plan around rear courtyard, flat parapet roofs, stepped central parapet, three-bay front, paired casements, entrance courtyard wall and stucco palette match Section 7. Accent-black arbor/vigas and generic wing openings hold features/materials down.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: U notch clear, no bbox openings over courtyard in sculpt.py; bowties painter-sort. Flat roofs pale inset, glass dark; no unevidenced chimney/dormer/signage. Arbor attached but miscoloured.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: reassignment to the Administration Building by documented dimensions remains assumptive, and wing openings are generic
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Entrance arbor and false vigas are now wood tone not accent-black, the symmetrical east front is reinforced with an entrance surround, and rear wing windows are added; the three-bay front and stepped central parapet read in render. U plan around rear courtyard, flat parapet roofs, paired casements, entrance courtyard wall and stucco palette match Section 7 and documented 70x75 ft dims. Footprint cap at 3 for the reassignment is unchanged, but no category is below 3.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, accent misuse removed with U notch clear and no openings over the courtyard; bowties painter-sort. No unevidenced chimney/dormer/signage.
