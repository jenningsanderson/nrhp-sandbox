---
nrhp_ref: 97001524
name: Goffstown High School
state: new-hampshire
county: hillsborough
city: Goffstown
address: 12 Reed St.
gers_id: 8f38e2f8-0a21-4513-8c76-11944a33f0c5
overture_version: 1
status: finished
lon: -71.597886663
lat: 43.019453267
eave_height_m: 11.6
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001524
sculpt: sculpt.py
anchor:
  lon: -71.597886663
  lat: 43.019453267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000000f327f3b3fe651c009c78734858245402b98423143e651c05dc5e237858245400d23731b43e651c06c770fd07d82454007184cb244e651c02bb693d27d824540012a66ce44e651c0b1f787d283824540a70c778945e651c01c38b1d183824540a70c778945e651c0c30655b48382454011a38c5d47e651c0abc486b883824540cac5185847e651c07c60c77f81824540a0ea460e47e651c0e7a0f07e818245401d51460147e651c0e46b2ae67b824540caae0f4647e651c0a3aaaee87b824540f932ac3d47e651c0ce1b278579824540307d546845e651c07418dd8b798245409bbd7d6745e651c06fe5db71798245407e795caf44e651c069e0ec7b79824540123933b044e651c0c2fddbc0788245406d173f3242e651c057ebc4e5788245404398913042e651c0d4de967e788245405007681140e651c0b092ea9678824540fd080d0e40e651c00a206bfc788245402dd8fcae3ee651c0041b7c0679824540ec1681b13ee651c07f5e02017c824540337e2b233fe651c055df54ff7b8245400f327f3b3fe651c009c7873485824540
  bbox:
  - -71.5981058
  - 43.0193022
  - -71.5975759
  - 43.0196905
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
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

# 97001524 — Goffstown High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1925+1948 Collegiate Gothic 3-story flat-roof brick school, roughly U-plan narrow courtyard north, west 1925 section, wider east 1948 auditorium/gym/classrooms, stone foundation/water table/cornice/string courses/sills/lintels, brick parapet, paired 6/2 sash original, 6/6 lower, 12/12+15/15 addition; west elevation central stepped parapet panel 'Goffstown High School', windowless end decorative brick panels, central 6 paired openings/floor, basement 6x 6/6; entrances N/S ends west section Tudor-arch stone surrounds; south 1948 triple portal, 12/12 center above, 15/15 gym windows east.

## Match decision

confident: point-in-footprint, score 90, U-plan outline matches nomination. Chosen GERS `8f38e2f8-0a21-4513-8c76-11944a33f0c5` v1, score 90.0,
dist 0.0 m, area 1385.0 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.597886663, 43.019453267), never the NRHP
point (-71.59784455799996, 43.019476746000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.
4. Judge gate: 3/2/3/4/3 = 3.00, HELD. Largest discrepancy: south windows one straight 12-window row across stepped south faces; sections ~9% over footprint area.
5. Fix round: sections re-cut to the stepped footprint outline (union ~1,390 m2 vs 1,385 m2 footprint); south windows re-placed on each actual stepped plane (west/connecting/east-deepest/SE-gym) with triple portal + 12/12 centre on the deepest face; west elevation rebuilt as 6 paired openings/floor + basement row; gym windows on both stepped east planes; courtyard inner walls windowed. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 11.6 m / total 12.7 m. Eave 11.6/total 12.7m stepped parapet: 3-story school photo proportion; no Overture height.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 97001524 Goffstown High School
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: South windows form one straight 12-window row across the stepped south faces; re-place them on the actual west/connecting/east wall planes.
footprintProblem: too-big
U-plan with west 1925 and wider east 1948 sections, flat parapet roofs and courtyard north is recognisable.
West six paired openings become singles, south row floats off the stepped facade, and gym/portal rhythm is approximate.
Cornice/string courses, name panel, decorative end panels and Tudor-arch entrances are present but token.
Point-in-footprint U outline matches, but modelled section areas sum ~9% over the 1385 m2 footprint.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Features remain token (blank name panel overlapping upper west windows, plain decorative end panels) and east/north rhythm is partly invented.
footprintProblem: none
Sections re-cut to the stepped outline (union ~1,390 m2 vs 1,385 m2 footprint) and south windows re-placed on each stepped plane with triple portal and 12/12 centre on the deepest face.
West elevation now has 6 paired openings per floor plus basement row, gym windows on both stepped east planes, courtyard walls windowed; no regression vs stage 3, improvement from prior mean 3.00.
