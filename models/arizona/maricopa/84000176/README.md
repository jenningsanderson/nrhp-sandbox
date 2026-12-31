---
nrhp_ref: '84000176'
name: White, E. M., Dairy Barn
state: arizona
county: maricopa
city: Tempe
address: 1810 E. Apache
gers_id: a856219a-912f-48a7-8d0d-62e156012894
overture_version: 1
status: finished
held_reason: null
lon: -111.90816374
lat: 33.4150548
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000176
sculpt: sculpt.py
anchor:
  lon: -111.90816374
  lat: 33.4150548
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d35a87591efa5bc00960144e1cb540403e84a7461efa5bc02f03290c25b54040793afcda1ffa5bc0943e631525b5404055d746e11ffa5bc042a89c4022b54040ccd9965c20fa5bc000e7204322b5404084132c6920fa5bc0c299a95a1cb54040d35a87591efa5bc00960144e1cb54040
  bbox:
  - -111.9082282
  - 33.4149263
  - -111.9080979
  - 33.4151942
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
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

# 84000176 — White, E. M., Dairy Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo viewed (Text not digitized). Square single-story concrete + river cobble dairy barn painted white, stepped parapet concrete copings + concrete pediment roof line, concrete columns regular intervals infilled river cobble courses, front signage + canopy main entry, two large glass-block windows either side entry, two rear additions stepped parapets plastered white.

## Match decision

Chosen GERS `a856219a-912f-48a7-8d0d-62e156012894` v1, score 90.0, dist 0.0 m,
area 318.7 m², sources OpenStreetMap, USGS Lidar.
Score90 point-in-footprint area319 margin54.7; footprint main square + rear addition matches description.
Anchor = footprint ring vertex-mean (-111.90816374, 33.41505480), never the NRHP point
(-111.90820767999998, 33.41494749700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -6.4..6.5,
   v -14.6..15.8 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: main barn remodelled SQUARE (11.3 x 11.3 m) with two separate lower rear additions, each stepped parapet; river-cobble stone texture with exposed concrete columns front and sides; glass-block grid bars on front windows; blank sign panel over canopy; roofs in roof material.

Palette WALL [0.92, 0.9, 0.84, 1] / ROOF [0.6, 0.55, 0.48, 1] / ACCENT dark glass [0.2, 0.22, 0.24, 1], TEXTURE ashlar,
from documented materials above. Heights eave 4.6 m / total 6.4 m:
Eave 4.6/total 6.4m single-story barn + stepped parapet/pediment; Overture h9.3 not used. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000176 White, E. M., Dairy Barn

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: main block modelled as a long rectangle (about 11x19 m) versus the documented square single-story barn, merging main square and rear addition into one mass
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Clean match (score 90, point-in-footprint, margin 54.7). Stepped parapet segments, centre concrete pediment, entry canopy on columns, large glass-block windows flanking entry, exposed front columns and rear addition are present. White palette is right but river-cobble infill courses and front signage are lost (ashlar texture ignored by renderer).

## Regression / detail check
Regression/detail: front column/window rhythm regular, canopy and pediment seated; stepped-parapet silhouette is weak in render.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 4/3.5/4/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: river-cobble infill courses and front signage lettering still only approximated (stone texture, blank sign panel)
footprintProblem: none
Critique: Main barn remodelled square (11.3x11.3 m) with two separate lower rear additions each with stepped parapet, matching documented square single-story concrete/river-cobble barn; exposed concrete columns front/sides, glass-block grid bars flanking entry, canopy and blank sign panel, pediment/stepped parapet silhouette present in front/opposite renders. Clean match (score 90, point-in-footprint, margin 54.7) gives footprint 4.
Regression/detail check: vs stage-3: long-rectangle massing regression corrected, column/window rhythm regular, canopy/pediment seated, no complexity without evidence.
