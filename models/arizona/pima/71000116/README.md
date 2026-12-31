---
nrhp_ref: '71000116'
name: Sosa--Carrillo--Fremont House
state: arizona
county: pima
city: Tucson
address: 145-153 S. Main St.
gers_id: 4a59829c-ac6d-4a9b-acbb-d8abcb462dfb
overture_version: 2
status: finished
held_reason: null
lon: -110.97434376
lat: 32.21941386
eave_height_m: 4.2
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000116
sculpt: sculpt.py
anchor:
  lon: -110.97434376
  lat: 32.21941386
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fc7e202f5abe5bc0b4386398131c40406cd8a5fc5abe5bc0d53e1d8f191c40407dadf0d35dbe5bc05232ef27191c4040dccfce0e5dbe5bc079967bdc121c4040fc7e202f5abe5bc0b4386398131c4040
  bbox:
  - -110.9744768
  - 32.2193256
  - -110.9742544
  - 32.21953
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 71000116 — Sosa--Carrillo--Fremont House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story adobe, stuccoed exterior, stone foundation, center-hall zaguan plan, originally flat mud roof on vigas with canales (later sloping roofs noted), French-door-length casements and 3-part main door with sidelights on S. Main St front, north/south walls originally blank, ramada/porch on east (rear) side. Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `4a59829c-ac6d-4a9b-acbb-d8abcb462dfb` v2, score 56.9, dist 3.1 m, area 348.3 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Sosa–Carillo House'.
Identity: name-sim 0.80 'Sosa–Carillo House', dist 3.1m.
Anchor = footprint ring vertex-mean (-110.97434376, 32.21941386), never the NRHP point [-110.97426574499997, 32.21951371700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.2×16.8 m modelled block (shrink 0.85/0.8 of footprint bbox where merged/oversize), u at 90°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.88, 0.82, 0.7, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Modelled at full named-footprint size (22.6x21.0 m, shrink removed); photo-present sloping (gable + cross-slope) roofs replace the flat roof, total height 5.5 m; stone foundation course differentiated in trim; blank side walls kept; panelized walls, flat opening panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.2 m / total 5.5 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 71000116 Sosa--Carrillo--Fremont House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: present sloping roofs in photo replaced by flat roof; modelled block shrunk inside named footprint
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: one-story stuccoed adobe, stone foundation, zaguan plan, originally flat mud roof on vigas/canales with later sloping roofs, French-door casements + 3-part door on S. Main front, blank north/south walls, east rear ramada. Photo shows later sloping roof planes.
- Render front+opposite: flat pale roof inset behind parapet reads as original roof, not photo-present roof. Front door + four tall casements and blank sides are right; rear ramada porch is attached/legible with columns, canales present. Openings regular, dark glass, with bowtie panelization shards; no floating openings, no unevidenced dormers/signage.
- Materials: tan stucco/pale roof/dark accent plausible; stone foundation not differentiated. Footprint: named footprint, dist 3.1 m, but modelled shrink 0.85/0.8, fit 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3.5/3.5/4 = 3.6
Verdict: PASS
Largest discrepancy: later sloping roof reads as one dominant gable/cross-slope mass over the full footprint, heavier than the low planes in the photo
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: Modelled at full named-footprint size (shrink removed); sloping gable + cross-slope roofs replace flat roof, stone foundation course differentiated in trim, blank side walls kept, rear ramada attached with columns, front French-door casements/3-part door regular dark-glass strip panels on modelled walls. Tan stucco/sloping-roof tone/dark glass palette matches; accent dark glass only. Named footprint dist 3.1 m, fit now uncapped.

Regression / detail check: vs stage-3: roof form and scale both corrected toward photo evidence, no complexity without evidence; openings regular, no floating panels, no unevidenced dormer/signage; canales/ramada silhouette retained.
