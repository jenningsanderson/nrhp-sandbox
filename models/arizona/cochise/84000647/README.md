---
nrhp_ref: '84000647'
name: El Paso and Southwestern Railroad YMCA
state: arizona
county: cochise
city: Douglas
address: 1000 Pan American Ave.
gers_id: c2270a5d-76bc-417e-a9cc-7920df71b731
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -109.55739644
lat: 31.3443438
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000647
sculpt: sculpt.py
anchor:
  lon: -109.55739644
  lat: 31.3443438
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000084752d6bac635bc0bfdaac5516583f400fdb711ea9635bc0e748788c3c583f40d2408754ac635bc050ab43c93f583f4047db42a1af635bc0283d789219583f4084752d6bac635bc0bfdaac5516583f40
  bbox:
  - -109.5575946
  - 31.3440908
  - -109.5571972
  - 31.3447233
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000647 — El Paso and Southwestern Railroad YMCA

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Mission Revival railroad YMCA: 1905 symmetrically massed 3-bay east elevation, ashlar-capped curvilinear parapets on projecting gable ends and central dormer, recessed centre bay with stair to porch and 2nd-floor balcony, tripartite round-headed windows, oculus ventilators, bracketed window hoods; 1918 south addition 4 bays with pier buttresses and curvilinear parapet; corbelled/brick chimneys documented. Photos 1-3 viewed.

## Match decision

Chosen GERS `c2270a5d-76bc-417e-a9cc-7920df71b731` v2, score 90.0, dist 0.0 m,
area 1305.7 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 90 point-in-footprint, area 1305.7m2, 67.3x19.4m long block.
Anchor = footprint ring vertex-mean (-109.55739644, 31.34434380), never the NRHP point
(-109.55730321399994, 31.34445219400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 67.3×19.4 m on footprint axes
   (u at -106.5°, offset (-6.7,-1.9) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): 1905 core set to documented 53x150ft with enlarged three projecting bays, tripartite arched windows with bracketed hoods, oculi, balcony on iron posts, and 5-step curvilinear parapets; 1918 south addition modelled one-storey and lower with buttresses, so the long gabled shed no longer overwhelms the composition. Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 7.2 m / total 9.6 m from nomination form and photo proportion.
Wall [0.84, 0.72, 0.6, 1], roof [0.55, 0.34, 0.26, 1], accent [0.5, 0.34, 0.28, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 84000647 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: 67.3m long gabled shed overwhelms the 1905 three-bay Mission Revival composition; curvilinear parapets are only stepped caps
footprintProblem: none

## Critique
Point-in-footprint match is strong and projecting end/centre bays, oculus ventilators, balcony, chimneys and arched windows are attempted. But front bays are small relative to the long block, 1918 addition/buttresses and bracketed hoods/tripartite windows are not distinct, roof is a single dominant slab.

## Regression/detail check
Oculi, chimneys and balcony are documented; window rhythm regular in code. Silhouette detail failure is parapet curvature and bay hierarchy.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: long gabled roof still overwhelms the three-bay Mission Revival composition and curvilinear parapets are stepped tokens
footprintProblem: none

### Critique
1905 core at documented 53x150ft with enlarged projecting bays, tripartite arched windows/hoods, oculi, balcony and lower one-storey 1918 south addition with buttresses improve the stage-3 shed reading. Long wall openings remain sparse and bracketed hoods/parapet curves are not distinct; point-in-footprint match is strong.

### Regression/detail check
Addition lowering/bay enlargement are documented, no regression; windows regular, oculi/chimneys present, no signage issue.
