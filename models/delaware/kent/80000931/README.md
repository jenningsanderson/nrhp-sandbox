---
nrhp_ref: '80000931'
name: Wyoming Railroad Station
state: delaware
county: kent
city: Wyoming
address: E. Railroad Ave.
gers_id: 49d94892-f495-480c-b865-ddd2e5796db8
overture_version: 4
status: finished
lon: -75.55830297142857
lat: 39.1186943
eave_height_m: 4.3
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000931
anchor:
  lon: -75.55830297142857
  lat: 39.1186943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005f23ee56bbe352c0a5507177318f4340358a9b09bce352c0883dfe1c308f4340947e6720bbe352c0f40d96fb2e8f4340245690b0b9e352c0222a9ec4318f4340a0b65730bbe352c05d3c17a1338f434005d8ecedbbe352c04c338232328f43405f23ee56bbe352c0a5507177318f4340
  bbox:
  - -75.5583519
  - 39.1186213
  - -75.5582086
  - 39.1187631
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 9ffab8f3-0e47-4b08-8db4-4a46711429eb
  judge_agent: 37271ca0-058a-44fd-9c37-490fed14bead
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000931 — Wyoming Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (awaiting independent judge).

## Evidence

NPS Text Sec.7 + Photos (8 views/details) viewed. Quote: 'one-sided type, single level, brick passenger depot constructed in 1872'; 'low mass of the 1-story brick building is offset by a regular placement of arch-headed doorways and windows defining three principal chambers'; 'low-hipped composition shingled roof with shallow bracketless eaves'; 'central bay of the building, defined on the facade by a projecting bow-front window, housed the ticket office'; flanking waiting rooms 'each with an arch-headed double door on both facade and rear elevations'; tall two-over-two sash, stretcher-brick arch heads. Photos: long brick depot, hipped roof, central bow/gablet on track facade, arched double doors, 2 windows on end walls, chimney.

Match decision: Top candidate chosen: score 38.7, dist 1.3 m, area 98.9 m2. FOOTPRINT PROBLEM (merged lobe): outline is L-shaped - station rectangle 12.1x6.1 m plus a 6.2x4.0 m lobe on the NE half of the track side, which the rectangular-plan nomination/photos do not show (likely ML merge with canopy/platform or adjacent structure). Model builds the documented rectangular depot + central bow-front, and fills the lobe only with a low platform canopy slab, labelled uncertain. Identity confident by 1.3 m distance + depot form; second candidate is a large building 10.7 m away.

Chosen GERS 49d94892-f495-480c-b865-ddd2e5796db8 v4, score 38.7, dist 1.3 m, area 98.9 m2,
Overture height 5.996756553649902, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 1.3m']. NRHP point [-75.55835486799998, 39.118728290000035] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55830297142857, 39.1186943), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/portico as documented; lettering not modelled.

Heights: eave 4.3 m, total 7.3 m. Eave 4.3 m / hip ridge 6.6 m from Photos proportions (1 story, low hip); Overture height 6.00 m consistent with ridge scale.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Stage 5 fix (judge KJ5 HELD 3.0/3.5/2.5/4.0/2.5=3.1)
Largest discrepancy addressed: removed invented low platform canopy, its columns and platform slab over the merged NE footprint lobe (lobe now left empty); added documented central bow-front gablet — faceted bow prism, cross-gable roof (eave 4.0/ridge 5.35) with sign board under it (lettering not modelled). Related: main hip lowered 6.6->5.9 m ridge (low shallow-eaved roof in photos), facade windows respaced away from bow, bow windows narrowed to faceted front. Regression check: arch-headed opening rhythm regular, track-side silhouette now depot+central gablet, no unsupported canopy. Rendered and viewed: gablet peak/sign visible, canopy gone. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge KJ5 — 80000931 Wyoming Railroad Station
Final scores: 3.0/3.5/2.5/4.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Invented low platform canopy over the merged NE footprint lobe obscures the track facade, while the documented central bow-front gablet is missing.
footprintProblem: merged
Justification: Massing/roof 3.0 — one-storey rectangular brick depot and hipped roof recognisable, but hip is steep/tall for the low shallow-eaved roof in photos and bow-front reads as a flat projection. Openings/bays 3.5 — regular arch-headed doors/windows and two end-wall windows match text/photos; facade is crowded beside the bow. Features 2.5 — arched heads and chimney present, but central gablet/signage absent and the large canopy slab is unsupported by nomination photos. Materials/color 4.0 — brick with lighter base course and dark composition roof plausible. Footprint fit 2.5 — depot rectangle fits, but L-shaped lobe is filled with invented canopy/platform rather than left as merge artefact. Regularity/silhouette: opening rhythm regular; canopy triangle and missing gablet distort the track-side silhouette.
Identity: Confident — 1.3 m match and depot form/plan converge; problem is merged footprint lobe, not wrong building.

## Re-judge (stage 5, KR2, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Merged NE footprint lobe is now left empty (honest, but polygon still does not match the documented rectangular depot), and bow-front/gablet proportions remain approximate.
footprintProblem: merged
Justification: Stage-5 fix verified in fresh render (candidate == stage-5) vs stage-3 and nomination photos (facade/south/end walls): invented platform canopy, columns and slab over the NE lobe removed, documented central faceted bow-front with cross-gable gablet and sign board added (lettering not modelled), main hip lowered to 5.9 m ridge for the low shallow-eaved roof, facade windows respaced from the bow. No regression: regular arch-headed doors/windows, two end-wall windows, chimney and track-side silhouette (depot + central gablet) now as photographed; no unsupported canopy. Massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 4.0 (brick, lighter base course, dark composition roof), footprint fit 3.0 (depot rectangle fits; lobe unmodelled merge artefact). Identity confident: 1.3 m match and depot form/plan converge. Passes exactly at mean 3.50, no category <3.
