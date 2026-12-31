---
nrhp_ref: '84001092'
name: Idaho Falls City Building
state: idaho
county: bonneville
city: Idaho Falls
address: 303 W. C St.
gers_id: 2d662795-7bbc-46b2-95e7-060236028c82
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0384668
lat: 43.4942612
eave_height_m: 10.2
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001092
sculpt: sculpt.py
anchor:
  lon: -112.0384668
  lat: 43.4942612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000bb59cd8470025cc046e460db47bf454083797e0775025cc0395849754bbf4540f34295f576025cc05322895e46bf45405edfe23c77025cc0dc05949746bf4540eddee57d77025cc0e86b96cb46bf4540937cdb0278025cc0775ac86d45bf45409fe5797077025cc0129557f844bf4540e6327f9678025cc073d712f241bf4540a5468dae77025cc0f673af3841bf454093ad896077025cc03e963e7441bf45406560d33975025cc09871aebc3fbf4540cac91f6775025cc09eec66463fbf454048a9842774025cc0e06b63473ebf4540bb59cd8470025cc046e460db47bf4540
  bbox:
  - -112.0386101
  - 43.4940881
  - -112.0381176
  - 43.4944903
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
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

# 84001092 — Idaho Falls City Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/3/2 = 2.80 HELD, footprintProblem: too-big; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1929-30 two-story reinforced concrete City Building on raised basement, sandstone/terra-cotta/rose brick, rectangular inset south/east entries, south main entrance double fluted Ionic columns, light-blue terra-cotta bands attic/watertable, City Building legend+eagles (plain), three doors steps, east attic inscription, rear fire garage doors, multipaned windows stone surrounds. Photo from south.

## Match decision

Score57.9 dist1.7m exact City Hall name, margin over annex/state office; footprint 37x28m incl rear section, main block modelled, north strip demoted.
Candidate score 57.9, dist 1.7m, area 924.6m2, evidence ['dist 1.7m', "name-sim 0.78 'Idaho Falls City Hall'"].
Anchor = footprint ring vertex-mean (-112.0384668, 43.4942612), never the NRHP point [-112.03834506099997, 43.494073557000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 37.0x25.4 m on footprint axes (u at 61deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 10.2 m / total 11.1 m from nomination stories/dimensions and photo proportion.
Wall [0.55, 0.32, 0.26, 1], roof [0.28, 0.26, 0.24, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Eagles/lettering plain panels; columns plain cyl. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Fuller rear fire-department section with garage doors within footprint, double Ionic column pairs, terra-cotta watertable/attic/roofline bands in trim, legend+eagle shield panels (plain), stone-surround multipaned windows, pilasters, basement windows. Historic inset kept; cap stands.

## Judge reviews

# Independent judge — 84001092 Idaho Falls City Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint includes the rear section with the north strip demoted and only a partial rear wing modelled, so footprint fit is capped at 2; light-blue terra-cotta bands, eagles/legend and multipaned stone-surround windows are not readable.
footprintProblem: too-big

Two-story rose-brick block with four-column Ionic portico, entablature, three entry doors and steps, raised-basement and attic bands, and east/south window rows captures the south elevation's composition.

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint still includes rear section with north strip demoted (cap 2); light-blue terra-cotta bands/eagles render as generic beige trim and rear garage section reads as a low shed, though Ionic columns and garage doors are now present.
footprintProblem: too-big
