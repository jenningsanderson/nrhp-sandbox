---
nrhp_ref: '87000934'
name: Burlington Carnegie Free Library
state: kansas
county: coffey
city: Burlington
address: 201 N. Third
gers_id: 6f891a48-723d-4561-b6af-f70137707915
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive too-big footprint
lon: -95.73428795
lat: 38.1961682
eave_height_m: 5.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000934
sculpt: sculpt.py
anchor:
  lon: -95.73428795
  lat: 38.1961682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b87eb04200ef57c0b86d293119194340c67df502fdee57c07c838a0519194340ae0d15e3fcee57c02c161ae31e194340a10ed02200ef57c06700b90e1f194340b87eb04200ef57c0b86d293119194340
  bbox:
  - -95.7343909
  - 38.1960761
  - -95.734185
  - 38.1962603
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive too-big footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000934 — Burlington Carnegie Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD 3/4/3/3/2 = 3.0, footprintProblem too-big — flag REMAINS (documented dims kept inside oversize footprint, not inflated); stage-5 fix awaiting re-judge.

## Evidence
1912 one-story red-brick Neo-Classical Carnegie library 56 ft N-S x 36 ft E-W, rusticated limestone raised foundation, ridge hipped roof, three-bay west facade, pedimented entry pavilion with double door/transom/steps/lightposts, hipped rear extension, NE chimney, paired 1/1 facade/rear windows, three singles N/S, foundation windows. Lettering not modelled. Section 7 read, Photos viewed. Mapillary not used — NPS text/photos sufficient.

## Match decision
Chosen nearest 6f891a48 v4, score 22.2, dist 17.8 m, area 345.9 m2, span 18.0x20.4 m, Microsoft ML. Assumptive (<=25 m, 201 N. Third frontage), identity_held: footprint ~1.8x documented area, so documented 11.0x17.1 m dimensions modelled inside it; judge to assess too-big footprint. Identity confidence medium.
Anchor = footprint ring vertex-mean (-95.73428795, 38.19616820), never the NRHP point [-95.73398316299995, 38.19621243900008].

## Model / stages / palette / heights
1. Massing: footprint-rooted documented dimensions, roof form per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: foundation/cornice bands, porch/pavilion/cupola, chimneys, steps/rails as documented.
5. Fix within footprint (footprint-held, too-big flag remains): roof ridge lowered 7.4→6.9 m and pavilion gable 6.1→5.8 m so roof mass dominates less; rear extension given east/side windows (was blank box); continuous limestone lintel/sill courses on facade+rear; proud blank entablature inscription panel and pediment tympanum medallion (lettering not modelled); brick darkened toward documented red. Model deliberately NOT enlarged to fill the 345.9 m² footprint — documented 56×36 ft retained. Regression check vs stage-3: paired/single window rhythm unchanged.
Heights eave 5.2 m / total 6.9 m from documented form and photo proportion (see sculpt.py).
Gaps/inference: unseen elevations follow documented rhythm; ornamental detail simplified; colors from nomination text (photos B/W).

## Judge reviews

# Judge — 87000934 Burlington Carnegie Free Library

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 and Photos
(cache-ks2-5) vs render of candidate.gltf. 1912 one-story red-brick Neo-Classical library
56x36 ft, rusticated limestone raised foundation, ridge hipped roof, three-bay west facade,
pedimented entry pavilion with double door/transom/steps/lightposts, hipped rear
extension, NE chimney, paired 1/1 facade/rear windows, three singles north/south,
foundation windows.

Scores: 3/4/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: the chosen footprint is about 1.8x the documented building area (345.9 m2, 18.0x20.4 m vs 56x36 ft), so the correctly sized model materially underfills its map footprint.
footprintProblem: too-big

Critique: massing/roof 3 — one-story block, ridge hip, entry pavilion and rear extension
are present, but the roof mass dominates and the rear extension reads as a blank box in
the render. Openings/bays 4 — paired facade/rear windows, three singles on each side and
foundation windows follow the nomination with regular rhythm. Features 3 — pavilion,
steps, lightposts on abutments, entablature bands and NE chimney are modelled; pediment
tympanum/entablature lettering and transom detail are simplified or absent. Materials/
color 3 — brick/limestone/dark-roof palette is coded from evidence, though the render
washes the red brick toward tan. Footprint fit 2 — assumptive nearest candidate at
17.8 m with oversize Microsoft ML footprint; identity and size fit are not established.

Regression/detail check: windows are regular paired/single groupings with no overlap
regression; chimney and pediment silhouettes are correct in kind, no dormers or statue/
spire issue; 'Carnegie Free Library' signage is not modelled. A rematch/footprint
correction matters more than added ornament.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + Photos (cache-ks2-5) vs stage-5 render, compared with stage-3.
Final scores: 3.5/4/3.5/3/2 = 3.2
Verdict: HELD
Largest discrepancy: footprint remains about 1.8x documented 56x36 ft area (345.9 m2 vs building), so correctly-sized model materially underfills its map footprint; rematch/footprint correction still needed.
footprintProblem: too-big
Critique: massing/roof 3.5 (lowered ridge/pavilion gable, rear extension no longer blank), openings/bays 4 (paired facade/rear, three singles N/S, foundation windows, regular), features 3.5 (pavilion/steps/lightposts/entablature panel/tympanum medallion/NE chimney; lettering not modelled), materials/color 3 (brick/limestone/dark roof coded, brick washes tan), footprint fit 2 (assumptive nearest, oversize ML footprint, identity_held).
Regression/detail check: paired/single rhythm unchanged vs stage-3, no overlap; chimney/pediment silhouette correct, no dormers/statue/spire issue.
