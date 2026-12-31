---
nrhp_ref: '84000765'
name: Acadia Ranch
state: arizona
county: pinal
city: Oracle
address: AZ 77
gers_id: 9562af4f-b7df-40e7-a406-fe97bf28ee23
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.76491887
lat: 32.60950737
eave_height_m: 3.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000765
sculpt: sculpt.py
anchor:
  lon: -110.76491887
  lat: 32.60950737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003716b94cf2b05bc0508a56ee054e40403b23a534f6b05bc02c0a606f074e40409a1139d8f6b05bc064a593b6024e4040f41d577ef4b05bc0ed180dcf014e40401e2ad725f4b05bc0fe91335e044e4040bf10cd97f2b05bc0999eb0c4034e40403716b94cf2b05bc0508a56ee054e4040
  bbox:
  - -110.7650662
  - 32.6094302
  - -110.7647888
  - 32.6096019
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 84000765 — Acadia Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

One-storey L-shaped Acadia Ranch main house: 29x40ft adobe core plus frame/stone additions east+south, wooden shed-roofed porch chamfered posts across north and most of west, central entry paired round-arched windows, paneled doors in additions interspersed 2/2 windows, hipped corrugated/V-crimp galvanized roof core+east wing, shallow gable south dining addition, eight chimney locations documented.

## Match decision

Chosen GERS `9562af4f-b7df-40e7-a406-fe97bf28ee23` v2, score 19.4, dist 85.5 m,
area 293.8 m², sources OpenStreetMap, Microsoft ML Buildings. named 'Acadia Ranch Museum' footprint 85.5m score 19.4 chosen over nearest 12.4m 153m2 footprint which fits documented 20x60ft outbuilding/guest house; name+size convergence, identity_held distance.
Anchor = footprint ring vertex-mean (-110.76491887, 32.60950737), never the NRHP point
(-110.76405327299994, 32.60905487200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-10.7, 12.26, -7.94, 8.4) m, u at 167.2°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): west shed porch with deck/posts added to north porch so L-plan wraps, eight chimneys at documented count along ridges, east frame addition in trim / south stone addition with base band, openings moved onto actual core/addition walls (south/east were on footprint bbox).

Palette WALL [0.9, 0.84, 0.72, 1] texture `stucco` (documented material), ROOF [0.7, 0.71, 0.72, 1],
ACCENT [0.34, 0.26, 0.18, 1]. Heights eave 3.3 m / total 5.2 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 84000765 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3.5/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: L-shaped plan and west porch are weak: model is mainly a hip-roof rectangle with north porch only, on a named footprint 85.5 m from NRHP point
footprintProblem: complex

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Adobe/stucco core+east wing under galvanized hip, south gable addition, north shed porch, central door with paired arched windows and three chimneys capture main elements. Only 3 of eight documented chimney locations, west porch missing, addition materials (frame/stone) undifferentiated.

## Regression / detail check
Regression/detail: arched pair beside door is a good identity detail; windows regular; chimney count/silhouette incomplete.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: L-shaped plan still reads mainly as hip-roof rectangle; named footprint 85.5 m from NRHP point, identity held
footprintProblem: complex

### Critique
West shed porch with deck/posts added to north porch so porch wraps, eight chimneys at documented count, east frame/south stone additions differentiated, openings moved onto actual core/addition walls; paired arched windows by central door retained. Chimneys are prominent.

### Regression / detail check
vs stage-3: west porch/chimney count corrected, windows regular, arched pair identity detail kept; massing L-read remains weak.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: named footprint 85.5 m from NRHP point and complex L-plan additions; identity/distance remain held
footprintProblem: complex

West shed porch with deck/posts now wraps with the north porch so the L-plan reads, eight chimneys at documented count, east frame addition in trim and south stone addition with base band differentiated, openings moved onto actual core/addition walls. Adobe/stucco core, galvanized hip, central door with paired arched windows match Section 7.

Regression/detail: arched pair retained, windows regular, chimney count/silhouette now complete and evidenced; roof planes remain sprawling but no unevidenced dormers/features added.
