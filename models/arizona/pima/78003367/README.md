---
nrhp_ref: '78003367'
name: Post Trader's Store and Riallito House
state: arizona
county: pima
city: Tucson
address: 5425 E. Fort Lowell Rd.
gers_id: f1b83830-de80-4317-a3d6-6c65fd7cd142
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.87752413
lat: 32.26070634
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003367
sculpt: sculpt.py
anchor:
  lon: -110.87752413
  lat: 32.26070634
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f7e05a9228b85bc07b59c97d61214040076eeef92bb85bc08caa155c622140401f3af3612cb85bc041f163cc5d2140405b446f4c2ab85bc012b57e445d2140402c05ee8a2ab85bc01f5503835a2140403888314429b85bc0903ef72f5a214040bbc50d0929b85bc0c531dcca5c2140406355ce2827b85bc0e3ee62505c21404028f801a326b85bc00ffffa32622140405cee827728b85bc09e4319aa62214040f7e05a9228b85bc07b59c97d61214040
  bbox:
  - -110.8777089
  - 32.2605648
  - -110.8773582
  - 32.2608235
publishable: false
footprint_problem: complex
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
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003367 — Post Trader's Store and Riallito House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text PDF not digitized (22KB stub); Photos/inventory sheet viewed: adobe/stucco, irregular one-story plan, flat roof with parapet, arched entry with carved wooden door, wood-frame windows with grill work, landscaped courtyard, Spanish-design pool/garage ancillary (not modelled). Photo: stepped parapet, arched doorway, small grilled windows. Evidence quality: NPS Text PDF not digitized (stub); Photos/inventory sheet viewed in cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `f1b83830-de80-4317-a3d6-6c65fd7cd142` v2, score 90.0, dist 0.0 m, area 591.2 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name None.
Identity: point-in-footprint 591m2.
Anchor = footprint ring vertex-mean (-110.87752413, 32.26070634), never the NRHP point [-110.87748822299994, 32.26067623700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.1×25.2 m modelled block (shrink 0.88/0.88 of footprint bbox where merged/oversize), u at 180°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.82, 0.72, 0.58, 1] roof [0.78, 0.74, 0.66, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Irregular complex massing (store range, house range, lower wing, courtyard notch) replacing the solid rectangle; stepped-parapet arched entry made legible with arch light, total height 5.6 m; small grilled windows on modelled/courtyard walls, duplicate generic arch removed; every range roofed; panelized walls, flat panels. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 4.4 m / total 5.6 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 78003367 Post Trader's Store and Riallito House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 2.5/2.5/2.5/3.5/2 = 2.6
Verdict: HELD
Largest discrepancy: irregular one-story complex modelled as solid 29.1x25.2 m rectangle; stepped-parapet arched entry barely legible
footprintProblem: complex

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence quality: nomination Text not digitized (stub); inventory/photo sheets only. Adobe/stucco, irregular one-story plan, flat roof/parapet, arched entry with carved wood door, wood windows with grill work, landscaped courtyard, Spanish-design pool/garage ancillary not modelled. Photos show stepped parapet, arched doorway, small grilled windows, irregular massing.
- Render front+opposite: flat pale roof behind parapet and entry bay present, but solid rectangle erases irregular plan/courtyard; generic windows on all four sides, duplicate arch at entry, grill work/carved door not legible. Openings on modelled walls, regular, bowtie shards; no floating elements, no unevidenced chimney/dormer/signage.
- Materials: tan stucco/pale roof/dark glass matches inventory. Footprint: point-in 591 m2 complex footprint, shrink 0.88, modelled rectangle too big/simplified for house+store, fit 2.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: point-in 591 m2 complex footprint with simplified irregular plan caps footprint fit at 2.5 (text not digitized, inventory/photo evidence only)
footprintProblem: complex

Score order: massing/openings/features/materials/footprint.

Critique: Irregular complex massing (store range, house range, lower wing, courtyard notch) replaces solid rectangle, every range roofed with pale flat slabs; stepped-parapet arched entry legible with arch light, small grilled windows as flat strip panels on modelled/courtyard walls, duplicate generic arch removed. Tan stucco/pale roof/dark glass matches inventory; accent dark glass only. Lower wing reads near-detached in opposite render and grill/carved-door detail remains minimal.

Regression / detail check: vs stage-3: rectangle-to-irregular massing is evidenced improvement, no feature deleted; openings regular and on walls, shards painter-sort; no unevidenced chimney/dormer/signage.
