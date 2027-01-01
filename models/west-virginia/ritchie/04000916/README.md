---
nrhp_ref: 04000916
name: Ritchie County Courthouse
state: west-virginia
county: ritchie
city: Harrisville
address: 115 E. Main St.
gers_id: d35fed13-bff8-48f2-84db-fb8f45d1b1df
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.051477375
lat: 39.2102498
eave_height_m: 9.6
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000916
anchor:
  lon: -81.051477375
  lat: 39.2102498
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003d68d1964e4354c0c105346cef9a43405bf4a9be4e4354c0b3147fcae79a4340265de96b4c4354c05ae322ade79a43400e1b1b704c4354c0a2c332ece69a43400a7b246f4a4354c0315008d3e69a4340637e6e684a4354c0a133c40ce89a434076db2a2d484354c0ddc13ef0e79a4340178ed607484354c032ef2719ef9a43403d68d1964e4354c0c105346cef9a4340
  bbox:
  - -81.0516812
  - 39.2101692
  - -81.0512714
  - 39.2104316
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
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

# 04000916 — Ritchie County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, pending re-judge; stage 4 was the judge gate).

## Evidence

2-story + raised basement ashlar sandstone Neo-Classical courthouse, flat roof, 2-story pedimented portico 4 fluted Corinthian columns, shield pediment, 2-story clock tower centre south with octagonal domed roof/cupola, urn finials, louvers, 11-bay main elevation 5 sash each side of entrance, balcony above, east 2 sash/story, west 8+6, rear 10 symmetric. Photo: long stone front, portico, domed clock tower.

## Match decision

Name-sim 1.00 dist 14 m score 51.0, 898 m2 footprint incl. portico projection; accepted on name convergence.
Anchor = footprint ring vertex-mean (-81.051477375, 39.2102498),
never the NRHP point [-81.05154847599994, 39.210045826000055]. Footprint 897.9 m2,
dist 14.0 m, score 51.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Ritchie County Courthouse. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.6 m, total 19.0 m from nomination
description + photo proportion; Overture height 5.323289394378662 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5 fix

Stage 5 (judge fix, HELD 3.30): clock tower narrowed (5.6→3.8 m) and raised with clock+louver on all faces, corner pilasters, urn finials, shield pediment disc; flat-roof slab thinned/lightened; rear corrected to 10 symmetric openings both floors, west to 8 first + 6 second, basement windows front/rear/west, balcony+brackets, step lamps, ashlar coursing bands, Corinthian capitals. `rounds/stage-5.gltf` = `candidate.gltf`, render `rounds/stage-5.png`; pending independent re-judge, status remains held.

## Judge reviews

# JUDGE — 04000916 Ritchie County Courthouse

Independent judge (did not sculpt). Evidence: cache-wv4 Section 7 (2-story + raised basement ashlar sandstone Neo-Classical, flat roof, 2-story pedimented portico 4 fluted Corinthian columns, shield pediment, 2-story clock tower centre south with octagonal domed roof/cupola, urn finials, louvers, 11-bay main elevation 5 sash each side of entrance, balcony, east 2 sash/story, west 8+6, rear 10 symmetric) and Photo (long stone front, portico, domed clock tower); candidate render and sculpt.py inspected, geometry not edited.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Long flat-roof stone block, pedimented portico and centred tower with octagonal dome present; tower is squat/wide (5.6 m square) vs slender taller tower in photo, dark flat-roof slab reads pitched/heavy in render. |
| Openings/bays | 3.5 | Main 10 sash + centre door/balcony door = 11 bays both floors and east 2/story correct; rear 9 not 10 symmetric, west 6/6 not 8+6, basement windows missing, clock only a front disc. |
| Features | 3.0 | 4 portico columns, pediment, steps, cornice/water-table bands, dome/cupola present; Corinthian capitals/fluting, shield pediment, urn finials, louvers, balcony brackets and lamps absent. |
| Materials/color | 3.5 | Pale ashlar sandstone palette and dark roof plausible vs photo; ashlar coursing absent, trim barely distinct, windows very dark. |
| Footprint fit | 3.0 | Name-sim 1.00 at 14 m, 897.9 m2 incl. portico projection, accepted on name convergence; modelled rectangle + portico area converges but plan is a plain rectangle approximating the trace, anchor unverified. |

Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.30
Verdict: HELD
Largest discrepancy: Clock tower too squat/wide and stripped of shield/urn/louver detail, so the courthouse silhouette does not match the slender domed tower dominating the photo front.

Specific fix instructions:
- Narrow and raise clock tower, add clock faces/louvers/pilasters, urn finials and shield pediment; lighten/thin flat-roof slab.
- Correct rear to 10 symmetric openings, west to 8 first-floor + 6 second-floor, add basement windows and balcony brackets.
- Regression/detail pass: main bay rhythm regular and correct, no regression; verify tower is dome/cupola not spire. No prior judged round.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv1/cache-wv4 nomination Section 7/photos, stage-5 render. Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (tower narrowed 5.6 to 3.8 m and raised, domed silhouette closer to photo; roof plane regression); Openings/bays 4.0 (rear 10 symmetric, west 8+6, basement front/rear/west, 11-bay main); Features 3.5 (clocks/louvers all faces, pilasters, urn finials, shield disc, balcony/lamps/capitals); Materials/color 3.0 (pale ashlar correct, roof too pale, pediment too dark, coursing grid heavy); Footprint fit 3.0 (name-sim 1.00 at 14 m, rectangle+portico approx., anchor unverified). Regression: window counts regular, tower not squat, roof colour is the new error.

Final scores: 3.5/4.0/3.5/3.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: Lightened flat-roof slab now reads as a huge pale pitched plane dominating the render, with a mismatched dark pediment and spoked-disc clocks, despite the corrected slender tower.
footprintProblem: none
