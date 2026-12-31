---
nrhp_ref: 100009943
name: El Rancho Hotel and Casino
state: nevada
county: elko
city: Wells
address: 1629 Lake Avenue
gers_id: 846a4b8a-86fd-4501-b5d4-baa4adfc7c66
overture_version: 1
status: finished
held_reason: null
lon: -114.96482455
lat: 41.112045625
eave_height_m: 7.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009943
anchor:
  lon: -114.96482455
  lat: 41.112045625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe5360b7bebd5cc006aba0585d8e4440a283899ac3bd5cc0aaa6da5d568e444062fc8fa7c0bd5cc0b2bd71ad518e4440becc66c4bbbd5cc0790261a7588e4440fe5360b7bebd5cc006aba0585d8e4440
  bbox:
  - -114.9650637
  - 41.1118676
  - -114.9645854
  - 41.1122237
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009943 — El Rancho Hotel and Casino

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

El Rancho Hotel and Casino (1949), 1629 Lake Ave, Wells.
Evidence: NPS Text/Photos NOT digitized (PNG placeholder both); substitute
nomination PDF via Nevada museums/SHPO (nvmuseums.org El-Rancho-reduced.pdf)
Section 7 + exterior Photos 0001-0003 viewed. Two-story brick commercial
building, storefront row first floor, double-hung/single-hung second floor,
brick belt/soldier courses, concrete aggregate panels between second-floor
windows with tan insets above, flat asphalt roof below brick parapet with
concrete cap, front (SE, Lake Ave) three bays: southern larger bay two small
storefronts + original overhead metal awning/sign 'El Rancho Hotel Bar &
Casino', centre bay two large storefront windows flanking main entrance,
northern bay three large storefront windows, transoms over centre/north
storefronts, paneled bulkheads, wood pilasters; second floor asymmetrical
windows/panels per bay; NE elevation five standard + two narrow second-floor
windows, first-floor exit/kitchen doors; SW two second-floor windows, NW rear
three + three boarded; large two-sided neon roof sign at SE corner (horse
with two riders, 'El Rancho Hotel / Cafe Bar Casino') — sign panels modelled,
horse/lettering not.
Match: 846a4b8a point-in-footprint, 755.8 m2, 34.4x21.9 m, score 103.
Frame u=NE along front, v=NW; front -v, southern bay -u.

## Match decision

846a4b8a score 103.0, point-in-footprint, polygon overlap 0.43, 755.8 m2 — clear margin over next (2.9). No duplicate GERS in tranche. Anchor = footprint ring vertex-mean (-114.96482455, 41.112045625),
never the NRHP point. Footprint 755.8 m2, dist 0.0 m,
score 103.0, sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.8 m, total 11.4 m. Eave/parapet 7.8 m two-story commercial from substitute Photos 0001-0003; total 11.4 m includes rooftop neon sign panels.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 100009943 El Rancho Hotel and Casino

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Substitute Section 7/photos 0001-0003 (NPS not digitized): two-story red-brick block, 3-bay storefront front, transoms/bulkheads, belt/soldier courses, concrete panels between upper windows, flat roof/parapet, awning, large two-sided roof sign. Render captures massing, storefront row, parapet and sign location; upper windows sparser than photo, panels plain. Point-in-footprint 755.8 m2, score 103.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 4, openings 3, features 3, materials 4, footprint 5.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/3/3/4/5 = 3.80
Verdict: PASS
Largest discrepancy: Rooftop neon sign is a plain dark rectangular panel (horse/riders/lettering absent) and second-floor front rhythm/panels are simplified; awning sign band plain.
footprintProblem: none

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Optional next round: shape sign panel toward oval/horse silhouette, densify/correct second-floor windows and tan panel insets per bay, add storefront pilasters/transom divisions. No footprint change.
