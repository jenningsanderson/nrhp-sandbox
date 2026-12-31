---
nrhp_ref: '02000753'
name: House at 317 East Eighth Street
state: arizona
county: pinal
city: Casa Grande
address: 317 E. Eighth St.
gers_id: 298a1aeb-acb9-472f-87c2-e1c9e467a27c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7499124
lat: 32.88033475
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000753
sculpt: sculpt.py
anchor:
  lon: -111.7499124
  lat: 32.88033475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f5a2d178fdef5bc0995d9c9db17040408326d3b2ffef5bc076e3dd91b1704040bfcb56a8ffef5bc0ae6aa400ac7040403148556efdef5bc0d2e4620cac704040f5a2d178fdef5bc0995d9c9db1704040
  bbox:
  - -111.7499816
  - 32.8802491
  - -111.7498432
  - 32.8804204
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000753 — House at 317 East Eighth Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

317 East Eighth Street: Moderne stucco house, less than 2000sqft, rounded corners, smooth unornamented walls, tall vertical windows reading as horizontal bands wrapping curved walls, circular windows and round attic vents, complex hipped asphalt roof, four receding front planes, porch pad with low stucco wall and later pier/trellis cover, entry facing east. Photo: white rounded-corner house, columned porch curve, hipped roof.

## Match decision

Chosen GERS `298a1aeb-acb9-472f-87c2-e1c9e467a27c` v1, score 90.0, dist 0.0 m,
area 238.6 m², sources OpenStreetMap, USGS Lidar.
score 90.0 point-in-footprint, area 238.6m2 (house plus garage/patio connection likely); margin 71.3. Rectangle on footprint axes with rounded front corners modelled as cylinders.
Next candidate: 09282328-4dc3-4b78-a808-38ae36710f36 score 18.7 dist 21.3 m area 208.6 m².
Identity: identity confident; area oversize flagged.
Anchor = footprint ring vertex-mean (-111.7499124, 32.88033475), never the NRHP point [-111.74995130299999, 32.88040122900003].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -89.3°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Shrunk merged house+garage/patio rectangle to documented <2000 sq ft (~175 m2) as four receding front planes with tall narrow window banks on each plane, larger rounded-corner cylinders at corners/steps, circular windows/round vent, entry door moved to east face, porch pad/low wall/pier/trellis at receded east plane, stepped complex hip roofs. Regression: regular banks, no invented chimney/signage.

Palette WALL [0.93, 0.9, 0.85] texture stucco, ROOF [0.45, 0.4, 0.36], ACCENT [0.15, 0.17, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.6 m / total 5.9 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000753 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3/3.5/3.5/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: single 18.8x12.8 m rectangle (238.6 m2 vs <2000 sq ft) merges house with garage/patio connection and erases the four receding front planes
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Moderne stucco house: rounded corners, smooth walls, tall narrow window banks wrapping curved walls, circular windows/vents, complex hipped asphalt roof, entry facing east, porch pad with low wall and later pier/trellis. Model has hip roof, small rounded front-corner cylinders, circular windows, narrow banks, trellis porch and white stucco palette, matching photo in broad form. But front is one flat plane, corner radius is token, door is on front not east, garage is absorbed into house mass, and hip is simple. Identity point-in-footprint, area oversize flagged.

## Regression / detail check
Stage-3 trellis/low wall documented as later addition, no over-complication; windows regular. Detail: round windows present, rounded-corner silhouette weak, no chimney/signage invented.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/2.5/3.5/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: merged house+garage/patio footprint (238.6 m2 vs <2000 sq ft) and tall window banks render as X/bowtie shards
footprintProblem: too-big

### Critique
Four receding front planes at documented <2000 sq ft, rounded-corner cylinders, circular windows/round vent, east entry, porch pad/low wall/pier/trellis and stepped complex hip roofs now convey the Moderne house. Smooth stucco palette correct. Receding planes are subtle and the tall narrow banks that should read as horizontal bands are mangled in render; black roof triangles remain.

### Regression / detail check
Regression vs stage-3: shrinkage and planes are documented, no invented chimney/signage; window-bank regularity regressed into X shards. Detail check: rounded corners/circular windows legible, dormer none documented/none added.
