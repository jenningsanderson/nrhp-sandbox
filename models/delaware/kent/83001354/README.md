---
nrhp_ref: '83001354'
name: James McColley House
state: delaware
county: kent
city: Milford
address: '414 NW Front St. (nomination: 500-502 NW Front St.)'
gers_id: af97acef-3b8f-40e4-8e1a-ea693a1217c6
overture_version: 4
status: held
lon: -75.43505632
lat: 38.912855359999995
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001354
anchor:
  lon: -75.43505632
  lat: 38.912855359999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dace520dd6db52c0f049cc58d97443409688015cdadb52c0a21c16b4da744340ba8cf6d3dadb52c05caad216d7744340c832b385d6db52c03f975fbcd5744340dace520dd6db52c0f049cc58d9744340
  bbox:
  - -75.4352312
  - 38.9127727
  - -75.4349397
  - 38.9129243
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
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
  sculptor_agent: 749825ef-c987-4d77-a77d-c163a3a2b46b
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001354 — James McColley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text K-193: 500-502 NW Front St, SW corner Front/Maple, lot 77 ft on Front x 112 ft Maple; "2-story, 5-bay building with double center entrances", west section brick (center passage + 2 bays), remainder frame, gable roof both halves with center cross gable pierced by lancet window, interior gable-end chimneys (west massive corbelled, east smaller), box cornice partial returns paired brackets, 2/2 sash no shutters, porch middle 3 bays tin roof turned posts sawn brackets spindle balustrade, two rear gable wings each central chimney, 1-story enclosed porch central yard. Photo p.1: white 5-bay facade, cross gable lancet, porch middle bays screened at east, both chimneys, neighbor house close east.

MATCH: REASSIGNED: top candidate 105.1 m2 dist 3.6 m north-east is too small for 5-bay house + rear wings and sits toward Maple Ave corner/neighbor; east 231 m2 candidate likewise across/neighbor. Chosen 2nd candidate 288.8 m2, score 29.5, dist 10.5 m, west of NRHP point on SW-corner lot, rectangle 23.2x12.5 m = ML merge of main block + rear wings + porch (and possibly east neighbor strip). Model occupies west/central part; east strip left unmodelled.

Identity confidence: medium after reassignment (no named candidate; lot position/size convergence, east strip uncertain). Chosen GERS af97acef-3b8f-40e4-8e1a-ea693a1217c6 v4,
score 29.5, dist 10.5 m, area 288.8 m2,
Overture height 5.854862689971924, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 10.5m']. NRHP point [-75.43481880599995, 38.912893008000026] (never the anchor).
Anchor = footprint ring vertex-mean (-75.43505632, 38.912855359999995), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/chimneys/porches as documented.

Heights: eave 6.0 m, total 9.6 m. Eave 6.0/ridge 8.8 m, chimneys 9.6 m from Photo p.1; Overture height 5.85 m near eave, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Footprint problem: merged/oversize ML rectangle; main width and east extent inferred, east strip unmodelled.

## Stage 5 fix (KF12)
Merged east strip is the neighbouring house in photo, so not modelled; instead removed slab extending toward it, leaving tight dark foundation plinths under modelled volumes only. Related: all chimneys dark brick (roof mat, west massive), west brick-section facade distinguished (whitewashed trim overlay, seam at centre passage) from frame east, screened east porch section added above rail, cross-gable lancet window added. Regression: 5-bay rhythm/double entrances/porch posts unchanged, openings regular. Rendered candidate (both azimuths) and viewed; candidate == rounds/stage-5.gltf. East extent/anchor remain unverified.

## Judge reviews

# Judge — 83001354 James McColley House (KJ12, separate critical judge, did not sculpt)
Final scores: 3.5/3.5/3.0/3.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Merged 23.2x12.5 m ML rectangle leaves an unmodelled east strip, so width, anchor and placement remain unverified.
footprintProblem: merged
Justification: Massing/roof 3.5 — 2-story 5-bay gable block, centre cross gable, two rear gable wings and enclosed central porch broadly match text/photo. Openings/bays 3.5 — five upper bays, double centre entrances and outer lower windows regular; cross-gable lancet not visible in render. Features 3.0 — brackets, porch posts/rail and four chimneys present, but screened porch section and corbelled west chimney not distinguished. Materials/color 3.0 — all-white clapboard loses west brick section and dark brick chimneys seen in photo. Footprint fit 2.5 — below bar: merged/oversize rectangle possibly including east neighbour strip; model occupies only west/central part.
Identity: Medium — reassigned unnamed candidate on SW-corner lot by size/position convergence; no named candidate, east extent uncertain, not proven wrong building.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged 23.2x12.5 m ML rectangle still leaves an unmodelled east strip, so main width, anchor and placement remain unverified.
footprintProblem: merged
Justification: Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Candidate verified identical to rounds/stage-5.gltf and rendered fresh; compared with cache-K7 nomination text K-193/photo p.1 and stage-3 render. Stage-5 related fixes landed: slab into east strip removed leaving tight foundation plinths under modelled volumes only, all chimneys dark brick with west stack massive, west brick-section facade distinguished by whitewashed overlay/seam, screened east porch section above rail, and cross-gable lancet window added. Massing 3.5 (5-bay gable block, centre cross gable, two rear gable wings, enclosed central porch), openings 3.5 (regular five upper bays, double centre entrances), features 3.5, materials 3.5 (white facade as photographed, dark roof/chimneys), footprint 2.5 (below bar: east strip attributed to neighbour but not verified, model occupies only west/central part of merged outline). Regression: bay rhythm/porch posts unchanged, openings regular, no unevidenced complexity. Identity: medium (reassigned unnamed candidate on SW-corner lot by size/position convergence; east extent uncertain, not proven wrong building).
