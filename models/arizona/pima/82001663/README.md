---
nrhp_ref: '82001663'
name: Cannon, Dr. William Austin, House
state: arizona
county: pima
city: Tucson
address: 1189 E. Speedway
gers_id: a623a327-a35b-4efd-9778-79b2b5aeae89
overture_version: 4
status: held
held_reason: identity_held reassigned from Smith footprint to Douglass/Cannon
lon: -110.95427414
lat: 32.23623594
eave_height_m: 3.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001663.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001663.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001663
sculpt: sculpt.py
anchor:
  lon: -110.95427414
  lat: 32.23623594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000098c9cbf511bd5bc0872062de3e1e4040849a215514bd5bc0aa9a20ea3e1e404096d7005b14bd5bc0dca0f65b3b1e404056d7a19a12bd5bc00b2593533b1e4040c117cb9912bd5bc0f36cfbc33b1e40401547d4fa11bd5bc0a06ea0c03b1e404098c9cbf511bd5bc0872062de3e1e4040
  bbox:
  - -110.9543674
  - 32.2361855
  - -110.9542212
  - 32.236295
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held reassigned from Smith footprint to Douglass/Cannon
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001663 — Cannon, Dr. William Austin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story L-plan Bungalow, stuccoed brick, south facade front-gable frontispiece (N-S) + hip-roofed east wing, open-truss cornice brackets, finials on gable apexes, elliptical attic ventilator in south gable, recessed corner entry under inset porch, oak/glass door with sidelights, 1/1 windows stucco sills, low-pitched rolled-asphalt roof over wood shingles, two stuccoed chimneys (one per section). Evidence quality: NPS Text Section 7 read; Photos PDF fetched to cache-az7-3. Mapillary not used.

## Match decision

Chosen GERS `a623a327-a35b-4efd-9778-79b2b5aeae89` v4, score 33.8, dist 6.2 m, area 158.2 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name 'Douglass House'.
Identity: REJECT 'Smith House' footprint (that is 82002090, immediately east per nomination); choose 'Douglass House' 158m2 dist6.2m — nomination title Cannon/Douglass House, adjacent east to Smith.
Anchor = footprint ring vertex-mean (-110.95427414, 32.23623594), never the NRHP point [-110.95415715599995, 32.23618886700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.2×11.6 m modelled block (shrink 0.96/0.96 of footprint bbox where merged/oversize), u at 180°, front +v.
2. Openings/features: panelized dark-glass openings on modelled walls per evidence; porches attached/legible; no unevidenced chimneys/dormers/signage.
3. Refinement: documented defining features, bands/parapets, palette wall [0.84, 0.76, 0.62, 1] roof [0.4, 0.36, 0.32, 1] accent [0.08, 0.12, 0.16, 1] (stucco); flat roofs pale behind parapets where applicable.

5. Fix round (stage 5): Panelized walls and flat window panels throughout (bowtie shards removed); side/rear window rhythm specified per modelled wall including rear door; cornice brackets confined to the front-gable block; ventilator/finial centred on the gable, total height 6.9 m to the finial/chimneys; evidenced features (front gable, hip wing, inset porch, two chimneys) retained. Saved `rounds/stage-5.gltf` (= candidate). Regression vs stage 3: no complexity without evidence, no evidenced feature deleted; identity/footprint/anchor unchanged.

Heights eave 3.9 m / total 6.9 m from nomination/photo proportion. Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001663 Cannon, Dr. William Austin, House (Pima County, tranche az7-3)

Independent judge (did not sculpt this building). Compared candidate.gltf renders (fixed isometric + opposite elevation) against nomination Section 7 text and Photos/inventory sheets in cache-az7-3, and sculpt.py/README palette and match notes. Renderer ignores wall texture; materials scored from sculpt.py wall/roof/trim/accent palette. Ship-everything: verdict records quality, model ships regardless.

Scores: 4/3/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: generic side/rear windows with bowtie shards; identity reassigned to Douglass House footprint caps footprint fit
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
- Evidence: one-story L-plan Bungalow, stuccoed brick, south front-gable frontispiece + hip-roofed east wing, open-truss cornice brackets, gable finials, elliptical attic ventilator in south gable, recessed corner entry under inset porch, oak/glass door with sidelights, 1/1 windows, low rolled-asphalt roof, two stuccoed chimneys. Photos confirm front gable, ventilator, inset porch.
- Render front+opposite: cross-gable front block not collapsed, east hip wing, inset porch attached/legible, disc ventilator, finial and two chimneys all present and documented. Openings regular dark glass on modelled walls, none floating, but rect windows show bowtie panelization shards and side/rear rhythm is generic; brackets run across whole front including hip wing. No unevidenced dormer/signage; chimneys evidenced.
- Materials: warm stucco/dark grey roof/dark glass matches stuccoed brick + asphalt palette. Footprint: identity_held reassigned from Smith footprint to Douglass/Cannon 158 m2 dist 6.2 m, shrink 0.96, fit capped 3.

## Regression / detail check
- Openings checked against modelled walls, not bounding box; floating bbox-edge openings noted above where present. Window regularity/bay rhythm checked; panelization shards/bowtie glazing noted where visible.
- Porch/tower/dome/chimney/dormer/signage checked against evidence: no unevidenced signage; unevidenced or missing chimneys/dormers and detached/floating elements noted above. Cross-gable/hip forms checked for collapse; defining features and silhouette details (finials, pediments, ventilators, parapets) checked against text/photos.
- Flat roofs, where present, are pale slabs inset behind parapets; dark glass accent checked, and accent-material bands/chimneys/foundations that render as black bands/blocks flagged above. No black bands other than those flagged.

## Re-judge (stage 5, separate from sculptor/judge/fixer)

Independent re-judge compared candidate.gltf (= rounds/stage-5.gltf, verified identical) front + opposite renders against nomination Section 7/photos in cache-az7-3 (Fort Lowell texts not digitized where noted), README/sculpt.py palette, and stage-3 for regression. Renderer ignores wall texture; materials/openings scored from sculpt.py/README too, residual painter-sort shards distinguished from geometry. Pass bar mean>=3.5, none<3, footprint>=3; identity/footprint caps honest and unchanged.

Final scores: 4/3.5/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: identity_held reassignment from Smith footprint to Douglass/Cannon footprint caps footprint fit at 3
footprintProblem: none

Score order: massing/openings/features/materials/footprint.

Critique: Front-gable block + hip-roofed east wing, inset porch, elliptical attic ventilator (disc panel in sculpt.py), gable finial and two stuccoed chimneys all present and documented; panelized walls and flat strip-panel windows throughout, side/rear rhythm specified per modelled wall including rear door, cornice brackets confined to front-gable block. Warm stucco/dark grey roof/dark glass palette, accent dark glass only. Ventilator reads rectangular in render due painter-sort strip shards, not geometry.

Regression / detail check: vs stage-3: bowtie shards and whole-front brackets addressed, evidenced features retained (ventilator/finial/chimneys checked against photo); openings regular, no unevidenced dormer/signage.
