---
nrhp_ref: '85000886'
name: Kratzka, Gus, House
state: arizona
county: pinal
city: Casa Grande
address: N. Maricopa and 3rd St.
gers_id: 326a1d39-dc2d-4cde-b7b5-d9ff2fcf5a22
overture_version: 2
status: finished
held_reason: null
lon: -111.75568545
lat: 32.87910557
eave_height_m: 3.5
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000886.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000886.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000886
sculpt: sculpt.py
anchor:
  lon: -111.75568545
  lat: 32.87910557
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f97827f5bf05bc097bdb6c8877040405f52c6095df05bc07299e49189704040f35080cd5ef05bc068fdd24785704040b3953c435df05bc0f861ce7d837040401f97827f5bf05bc097bdb6c887704040
  bbox:
  - -111.7557863
  - 32.8790128
  - -111.7555846
  - 32.8791983
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000886 — Kratzka, Gus, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1929 large one-storey rusticated concrete-block bungalow (now Casa Grande Art Museum), medium gable composition shingles broad overhang exposed eaves bracketed main gable, full-length open porch rusticated block walls low square piers, stuccoed tapered porch gable central peak, stuccoed porch side walls arch, five-light window lattice ventilator under gable, steep gable dormer west slope, rear roof hipped latticed gablet, 3-light windows flank offset 3-light paneled door, south iron-grilled windows central door small windows.

## Match decision

Chosen GERS `326a1d39-dc2d-4cde-b7b5-d9ff2fcf5a22` v2, score 39.1, dist 0.9 m,
area 187.9 m², sources OpenStreetMap, Microsoft ML Buildings. score 39.1 at 0.9m, named Casa Grande Art Museum = Kratzka house reuse; 188m2 fits large bungalow.
Anchor = footprint ring vertex-mean (-111.75568545, 32.87910557), never the NRHP point
(-111.75560604799995, 32.87910423400007).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-8.85, 8.85, -5.33, 5.33) m, u at 55.2°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): roof composition simplified to one main gable + porch shed with narrow tapered central porch gable; rear hip and intersecting rear gablet removed (latticed vent flush on rear gable), lattice ventilator grid, bracketed eaves, iron grille bars on rear windows, porch arch openings seated in side walls, dormer seated on west slope.

Palette WALL [0.64, 0.57, 0.49, 1] texture `ashlar` (documented material), ROOF [0.42, 0.35, 0.29, 1],
ACCENT [0.3, 0.24, 0.18, 1]. Heights eave 3.5 m / total 6.1 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 85000886 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: main gable, rear hip, porch gable, dormer and rear gablet roofs intersect messily in render, obscuring the bungalow roof composition
footprintProblem: none

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Large rusticated-block one-storey bungalow, full-length porch with square piers, tapered stucco porch gable, arched porch side walls, offset door flanked by windows, west dormer and rear latticed gablet are present; 188 m2 named-reuse footprint fits. Bracketed eaves/lattice ventilator and iron-grilled south windows are simplified. Text PDF not digitized; judged from Photos/inventory + photos.

## Regression / detail check
Regression/detail: front openings regular; dormer/gablet present as documented but roof intersections are over-complex; porch arch openings float in side walls.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: porch/dormer composition is on far/west faces in standard render; rear latticed gablet simplified to flush vent panel
footprintProblem: none

### Critique
Roof simplified to one main gable + porch shed with narrow tapered central porch gable; intersecting rear hip/gablet removed, lattice ventilator grid, bracketed eaves, iron grille bars, porch arches seated in side walls, west dormer seated; rusticated-block bungalow, offset door/flanking windows and 188 m2 named-reuse footprint fit. Text PDF not digitized.

### Regression / detail check
vs stage-3: messy roof intersections removed without losing documented dormer/ventilator/grilles, front openings regular, porch arches no longer float.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: documented rear hip/latticed gablet simplified to a flush rear-gable vent; lattice ventilator reads as a dark patch
footprintProblem: none

Roof composition simplified to one main gable plus porch shed with narrow tapered central porch gable, resolving the stage-3 intersecting-roof mess. Full-length porch with square piers, arched porch side walls, offset door flanked by windows, west dormer, bracketed eaves, lattice ventilator and iron grille bars match inventory/photos (text PDF not digitized); named-reuse footprint fits.

Regression/detail: front openings regular, dormer/porch gable silhouettes legible, no invented chimney; removing rear hip/gablet deletes an evidenced feature, but the flush latticed vent retains the detail cue and overall silhouette is closer to the bungalow evidence than stage-3.
