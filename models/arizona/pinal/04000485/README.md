---
nrhp_ref: 04000485
name: Brockway, Dr. George M. and Esther A., House
state: arizona
county: pinal
city: Florence
address: 501 S. Central Ave.
gers_id: 7ae9b3e9-04b3-4c98-8b0e-d52785ebf009
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.39100905
lat: 33.02885915
eave_height_m: 3.4
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000485.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000485.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000485
sculpt: sculpt.py
anchor:
  lon: -111.39100905
  lat: 33.02885915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000098e02fc104d95bc0397d3d5fb3834040611d22c907d95bc0d46f157ab3834040bb3775d407d95bc082f3f3f0af834040f2fa82cc04d95bc0e8001cd6af83404098e02fc104d95bc0397d3d5fb3834040
  bbox:
  - -111.3911029
  - 33.0288036
  - -111.3909152
  - 33.0289147
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000485 — Brockway, Dr. George M. and Esther A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

One-storey stuccoed adobe/woodframe Colonial Revival (Late Transitional), square plan, cross-hipped corrugated sheet-metal roof over shakes, 10ft ceilings, symmetrical west front central door flanked by 1/1 windows, full-width 6.5ft front porch (concrete deck, 4in wood posts, hipped roof, no balustrade), rear kitchen/bath lean-to conversion.

## Match decision

Chosen GERS `7ae9b3e9-04b3-4c98-8b0e-d52785ebf009` v4, score 25.1, dist 14.9 m,
area 206.0 m², sources Microsoft ML Buildings. nearest footprint 14.9m, score 25.1, margin only 2.5 over neighbour; assumptive match, identity_held.
Anchor = footprint ring vertex-mean (-111.39100905, 33.02885915), never the NRHP point
(-111.39105841699995, 33.02867083600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.03, 0.97, 0.03, 0.97) of footprint extents
   (-8.64, 8.64, -5.96, 5.96) m, u at 178.8°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): square-plan core+porch centred in elongated assumptive footprint (bays no longer stretched), porch lowered/separated from main hip with six posts and beam, rear lean-to as distinct shed-roof volume with rear windows; identity/footprint remain assumptive.

Palette WALL [0.88, 0.81, 0.69, 1] texture `stucco` (documented material), ROOF [0.62, 0.63, 0.64, 1],
ACCENT [0.3, 0.24, 0.18, 1]. Heights eave 3.4 m / total 5.3 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 04000485 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (14.9 m, margin 2.5) is elongated 17x12 m/206 m2 for a documented square-plan house, so identity and proportions are unverified
footprintProblem: too-big

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
One-storey stucco mass, cross-hipped metal roof, symmetrical central door flanked by windows and full-width hipped porch on posts match text/photos in type. Elongated plan stretches bay rhythm; rear lean-to is only a low box; porch posts sparse.

## Regression / detail check
Regression/detail: window rhythm regular; no invented chimney/dormer; porch roof merges into main hip in render, weakening cross-hip read.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive nearest footprint (14.9 m, margin 2.5) is elongated 17x12 m/206 m2 for a documented square-plan house; identity/proportions unverified
footprintProblem: too-big

### Critique
Square-plan core+porch now centred in the elongated footprint so bays are no longer stretched; porch lowered/separated from cross-hip with six posts/beam, rear lean-to is a distinct shed volume. Symmetrical door/flanking windows and stucco/metal palette match.

### Regression / detail check
vs stage-3: porch/main-hip merge resolved, window rhythm regular, no invented chimney/dormer; unused elongated footprint remains the identity risk.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: assumptive nearest footprint is elongated for a documented square-plan house, so identity/proportions remain unverified despite square core centred within it
footprintProblem: too-big

Square-plan core and porch now sit centred in the elongated footprint so bays are no longer stretched; porch is lowered/separated from the cross-hipped metal roof with posts/beam, and rear shed lean-to is a distinct volume with rear windows, per Section 7 (one-storey stuccoed adobe, symmetrical west front, central door, full-width hipped porch).

Regression/detail: window rhythm regular, no invented chimney/dormer; porch roof now separates from main hip. Identity/footprint problem unchanged by design.
