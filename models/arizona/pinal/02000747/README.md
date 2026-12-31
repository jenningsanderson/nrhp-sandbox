---
nrhp_ref: '02000747'
name: Casa Grande Dispatch
state: arizona
county: pinal
city: Casa Grande
address: 109 E. Second St.
gers_id: abd3366f-fdbd-4aa5-a9f0-a489f13ad1a4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75335999
lat: 32.87666011
eave_height_m: 4.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000747
sculpt: sculpt.py
anchor:
  lon: -111.75335999
  lat: 32.87666011
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000006149038937f05bc02edb98e83d7040406ba631103af05bc0eaa2d75537704040d0decfdf3af05bc02cb24236357040403049658a39f05bc021ae9cbd33704040a899a4e837f05bc0b4d194f837704040a82913c836f05bc0ae2e02be3670404096314ff836f05bc0a36cdb41367040402c6a8bc635f05bc06812abf5347040406d872b0c36f05bc0d36c794034704040fdbd141e34f05bc0e6f747293270404093b4d1ef31f05bc007a2ddd7377040406149038937f05bc02edb98e83d704040
  bbox:
  - -111.7535934
  - 32.8765308
  - -111.7530479
  - 32.8768893
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000747 — Casa Grande Dispatch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

Casa Grande Dispatch: Commercial/Mission Revival brick newspaper office, original 50x100ft lot building doubled by post-1940 side/rear additions, flat parapet roof with pediment-shaped Mission parapet and ornamental brick coping, large brick arch on front facade with display window, exposed brick pilasters, large storefront. Photo: dominant arched brick front, lower side addition right.

## Match decision

Chosen GERS `abd3366f-fdbd-4aa5-a9f0-a489f13ad1a4` v1, score 34.1, dist 5.9 m,
area 918.0 m², sources OpenStreetMap, USGS Lidar.
score 34.1, dist 5.9m, area 918m2 matching original ~465m2 doubled by additions; rival 253m2 at 7.1m rejected as neighbour (size convergence to doubled building). Exact polygon prism, arch on modelled SW front segment.
Next candidate: c66442b7-1117-4b69-bd54-4654b539b33a score 32.9 dist 7.1 m area 253.1 m².
Identity: identity_held: margin only 1.2, resolved by documented doubled size.
Anchor = footprint ring vertex-mean (-111.75335999, 32.87666011), never the NRHP point [-111.75355518899994, 32.87677131600003].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -32.6°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Distinguished post-1940 addition from original brick: pale stucco concrete-block skin wrapping side/rear/notch faces, stepped addition parapets on three sides, red clay-tile shed porch on posts over side entry door (roof palette now red tile), widened large brick arch to fill one-bay front and removed invented flanking windows. Regression: pilasters/pediment parapet retained, openings regular.

Palette WALL [0.52, 0.28, 0.2] texture brick, ROOF [0.32, 0.3, 0.28], ACCENT [0.14, 0.18, 0.22]
— chosen to read as the documented material, not generic tan.
Heights eave 4.6 m / total 5.9 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000747 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3/3/3/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: entire doubled building (918 m2) is modelled as uniform brick at one height; the post-1940 stucco concrete-block side/rear addition with stepped parapet and red-tile porch is not distinguished
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Commercial/Mission brick newspaper building: original 50x100 ft, large brick arch with display window, brick pilasters, pediment-shaped parapet with ornamental brick coping; addition doubles size, wraps side/rear in stucco block, stepped parapet, tile shed porch, entry moved to side. Model has exact polygon, big arch, pilasters and stepped pediment boxes, but arch front segment is narrow, flanking windows are invented rhythm, addition openings generic, and materials read brick throughout (palette brick; render tan). Margin over rival was only 1.2, resolved by doubled size, identity_held.

## Regression / detail check
Stage-3 pediment/pilasters documented; no window irregularity. Detail: tile porch/signage absent (sign omission acceptable), stepped addition parapet missing.

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: post-1940 stucco addition, stepped parapets and widened brick arch remain barely distinguishable; huge black flat roof dominates
footprintProblem: complex

### Critique
Doubled 918 m2 complex is modelled with pale stucco skin on side/rear/notch, stepped addition parapets, red-tile shed porch over side entry and a widened one-bay brick arch with pilasters/pediment parapet. In render the addition still reads as blank tan walls, arch/storefront are weak from most angles, and materials distinction relies on palette rather than legible form.

### Regression / detail check
Regression vs stage-3: invented flanking windows removed, pilasters/pediment retained, no evidenced feature deleted; stucco/stepped-parapet/tile-porch additions are documented but under-legible. Detail check: no signage invented, arch silhouette weak.
