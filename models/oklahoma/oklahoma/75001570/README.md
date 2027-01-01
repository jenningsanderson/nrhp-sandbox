---
nrhp_ref: '75001570'
name: Fairchild Winery
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1600 81st St., NE
gers_id: cb862837-9003-4481-96d6-c5964d6f3f0b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.4863694
lat: 35.55446695
eave_height_m: 2.6
total_height_m: 3.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001570
sculpt: sculpt.py
anchor:
  lon: -97.4863694
  lat: 35.55446695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020ad7b751f5f58c0f32e281df6c641403dc626431f5f58c099391389f8c641403d7bd399205f58c0f8cb82e4f8c6414019d3026a205f58c0cdfee5fffac64140f56915fd215f58c02c91555bfbc6414000fe2955225f58c0ff1e61bdf6c6414020ad7b751f5f58c0f32e281df6c64140
  bbox:
  - -97.4864705
  - 35.5543858
  - -97.4862831
  - 35.5545458
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001570 — Fairchild Winery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1893 Fairchild Winery vault: 14x41ft half-subterranean reddish sandstone structure, side walls ~5ft, extremely shallow arched stone roof covered with dirt, three ceiling vents, massive oak door, spring house beside arched doorway, rock patio. Photo viewed: interior vault (exterior low mound).

Cache: `cache-ok7-5/75001570-Text.pdf` + `75001570-Photos.pdf` (sequential fetch, no 429).
Mapillary not used.

## Match decision

chosen GERS cb862837-9003-4481-96d6-c5964d6f3f0b v2, score 90.0, dist 0.0m, area 198m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 72.2 over next candidate. awaiting judge; footprint larger than 14x41ft vault (includes patio/spring house area), modelled low vault within it
Anchor = footprint ring vertex-mean (-97.48636940, 35.55446695), never the NRHP point
(-97.48642806199996, 35.55449615300006). Model frame u at -7.6°, model 16.2×15.7 m
centred (-0.2, -0.2) in footprint frame.

## Model / stages / palette / heights

1. Massing: footprint-rooted block/prism per nomination form and roof.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented;
   lettering not modelled.

Heights eave 2.6 m / total 3.6 m from nomination
stories/dimensions and photo proportion. Wall [0.62, 0.42, 0.34, 1], roof
[0.5, 0.48, 0.38, 1], accent [0.4, 0.3, 0.22, 1], texture stone.
Gaps/inference flagged in held_reason and evidence above; unseen elevations
follow the documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("footprint larger than 14x41ft vault (includes patio/spring house area), modelled low vault within it") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 75001570 Fairchild Winery
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: footprint larger than 14x41ft vault (includes patio/spring house area), modelled low vault within it
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1893 Fairchild Winery vault: 14x41ft half-subterranean reddish sandstone structure, side walls ~5ft, extremely shallow arched stone roof covered with dirt, three ceiling vents, massive oak door, spring house beside arched doorway, rock patio. Photo viewed: interior vault (exterior low mound). Model: 1. Massing: footprint-rooted block/prism per nomination form and roof. 2. Openings/features: bay rhythm, doors/windows per Section 7/photos. 3. Refinement: bands/cornices, porch/tower/chimneys/signage blocks as documented; lettering not modelled. Match: chosen GERS cb862837-9003-4481-96d6-c5964d6f3f0b v2, score 90.0, dist 0.0m, area 198m2, sources ['Esri Community Maps', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'], margin 72.2 over next candidate. awaiting judge; footprint larger than 14x41ft vault (includes patio/spring Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (2 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: footprint larger than 14x41ft vault (includes patio/spring house area), modelled low vault within it
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1893 Fairchild Winery vault: 14x41ft half-subterranean reddish sandstone structure, side walls ~5ft, extremely shallow arched stone roof covered with dirt, three ceiling vents, massive oak door, spring house beside arched doorway, rock patio. Photo viewed: interior vault (exterior low mound). Cache: Stage-5 fix components: arch (evidence-supported: arch; unsupported/generic: none); triangles 242->280, bbox [17.1, 4.1, 17.2]->[17.1, 4.1, 17.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
