---
nrhp_ref: '74000603'
name: Laurel
state: delaware
county: new_castle
city: Wilmington
address: 619 Shipley Rd.
gers_id: 7f176924-4ac0-4204-831b-f3bc6788594c
overture_version: 1
status: held
lon: -75.5168089
lat: 39.77354032
eave_height_m: 3.4
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000603
anchor:
  lon: -75.5168089
  lat: 39.77354032
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002519839815e152c0c3adcca502e343406d5bef9213e152c030cc5367ffe243404b917c2510e152c004c5347804e34340269bbc1212e152c0326b73ad07e343402519839815e152c0c3adcca502e34340
  bbox:
  - -75.5169431
  - 39.7734193
  - -75.5166105
  - 39.7736718
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74000603 — Laurel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate (verified by
`cmp` after final render fixes; stages regenerated from the same script).
Status held, pending independent judge. No Mapillary used; NPS photos sufficient.

## Match decision
Identity confidence: confident after reassignment — Overture name Laurel + centroid matches published coordinates; NRHP point is offset north to a neighbour. Chosen GERS 7f176924-4ac0-4204-831b-f3bc6788594c v1,
score 28.0, dist 37.0 m, area 377.6 m2,
Overture height None, name 'Laurel', evidence ["name-sim 1.00 'Laurel'"].
NRHP point [-75.51678974499998, 39.77400322700004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5168089, 39.77354032), unverified.

## Evidence
"The basic shape of the house is an ellipse with pentangular wings, one on the end of the ellipse and one on its side"; "solid, fieldstone walls with only clerestory windows facing the road and wide open expanses of glass facing the private woods"; fieldstone + Honduras mahogany, central hearth, cantilevered overhangs (Text Sec.7); Photos p.1 entrance viewed. REASSIGNED: top candidate 50f61fe9-034f-4d85-b0a8-ce9b338c5b20 (score 37.6, dist 2.4 m, 225.0 m2 stepped rectangle) rejected as neighbouring house north; chosen candidate is named "Laurel", centroid 39.77355/-75.51678 matching published Laurel coordinates (Wikipedia/SAH Archipedia, checked 2026-12-31).

## Model / stages
1. Massing: Ellipse/hemicycle stone prism inside the rectangular Overture outline + pentangular end and side wings, flat cantilever roof slabs at varied heights, clerestory band road side, wide glass woods side, central hearth chimney, terraces.
2. Openings/features: bays/doors/windows per Sec.7 + photos; unseen elevations follow documented rhythm.
3. Materials/refinement: palette/texture, cornices/bands, chimneys/dormers/portico details as documented; render checked, obvious errors fixed (porch/roof/bracket fixes before stage-3 was saved).

Heights: eave 3.4 m, total 4.6 m (see sculpt.py SPEC note).

## Uncertainties
FOOTPRINT PROBLEM: chosen Overture outline is a simplified 15.2x24.7 m rectangle, not the ellipse; ellipse/wings are modelled inside it, so footprint fit is approximate. Wing angles/heights inferred; anchor unverified.

## Stage 5 fix (NF7)
Uniform elliptical disc roof broken into stepped levels: west cap 3.42 m, east cap 3.56 m, raised central roof 3.82 m over a clerestory riser, each outlined by a pale fascia; pentangular end/side wing roofs lower (3.09/2.85 m) and projecting clear of the ellipse. Fragmented clerestory/glass triangles replaced by continuous curved bands (clerestory on road/stone side, wide glass on woods side) divided by brown mahogany piers; recessed stone entrance moved to the road-facing end-wing wall between protruding fieldstone cheeks under a flat canopy with forecourt pad (Photo p.1); hearth mass enlarged, terraces at three levels, stone wall darkened. Rendered and viewed (glass side; entrance/clerestory on far road side); candidate = rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge NJ9 — 74000603 Laurel (separate critical judge, did not sculpt)

Final scores: 3.0/2.5/2.5/3.0/2.5 = 2.7
Verdict: HELD
Largest discrepancy: A single uniform elliptical disc roof swallows the pentangular wings and varied roof levels, and the clerestory/glass walls read only as fragmented triangles rather than solid stone road wall versus open glass woods wall.
footprintProblem: unsure-match

Justification: Massing/roof 3.0 — ellipse plus end/side pentangular wings and cantilevered flat slabs follow Text Sec.7 in concept, but the render is one dominant disc with wings subsumed and little of the documented terrace/roof-height variation. Openings/bays 2.5 — clerestory band and wide glass are coded, yet illegible in the render; the recessed stone entrance of Photo p.1 is not recognisable (door sits on the end wing). Features 2.5 — central hearth is a small flush box, terraces are plain slabs, mahogany piers do not read. Materials/color 3.0 — ashlar/fieldstone texture, brown roof and mahogany/glass accents are the right palette, though walls render pale. Footprint fit 2.5 — chosen Overture outline is a simplified 15.2x24.7 m rectangle, not the ellipse; the ellipse is fitted inside it, so plan fit is approximate.
Identity confidence: moderate-confident — reassigned from the NRHP point (offset to a northern neighbour) to the footprint named "Laurel" whose centroid matches published coordinates; identity is plausible but the outline shape does not corroborate the ellipse. Evidence: cached Text Sec.7 and Photos p.1 entrance; candidate rendered to judge-scratch-NJ9/74000603-render.png and viewed.

## Re-judge NR7 — 74000603 Laurel (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/3.5/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Stepped roof levels are coded but still read in render as one dominant elliptical disc, with the central hearth only a small pale box; the rectangular Overture outline still does not corroborate the documented ellipse plan.
footprintProblem: unsure-match

Justification: Stage-5 fix verified in sculpt.py and render (judge-scratch-NR7/74000603-render.png, candidate = stage-5 by cmp): roof broken into west 3.42 / central 3.82 over clerestory riser / east 3.56 caps with pale fascia, pentangular wing roofs lower (3.09/2.85) and projecting clear; fragmented triangles replaced by continuous curved bands — clerestory on road/stone side, wide glass on woods side (visible in render) divided by brown mahogany piers; recessed entrance with fieldstone cheeks, canopy and forecourt coded on road-facing end-wing wall per Photo p.1 (far side in this render); hearth enlarged, terraces at three levels. No regularity regression. Massing/roof 3.5 — ellipse + end/side pentangular wings and varied levels now present, but level steps are subtle and disc still dominates. Openings/bays 3.5 — stone-vs-glass contrast now legible; clerestory/entrance not visible from render angle. Features 3.0 — hearth/terraces/canopy present but plain. Materials/color 3.5 — palette scored in sculpt.py: WALL fieldstone [0.37,0.31,0.26] TEXTURE ashlar (darkened), brown roof/mahogany piers, blue-grey glass accent; beige render walls ignored per brief. Footprint fit 2.5 — unchanged by stage 5: chosen outline is a simplified 15.2x24.7 m rectangle, ellipse modelled inside it, below footprint pass bar, so HELD despite improvement (prior 2.7). Identity: moderate-confident — reassigned to footprint named "Laurel" matching published coordinates; outline shape does not corroborate ellipse.
