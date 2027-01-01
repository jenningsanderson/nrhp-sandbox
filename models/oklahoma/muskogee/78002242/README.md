---
nrhp_ref: '78002242'
name: Oktaha School
state: oklahoma
county: muskogee
city: Oktaha
address: Off U.S. 69
gers_id: 272943b6-c08e-4fe9-8ae7-4359288878fc
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.47163628
lat: 35.57646805
eave_height_m: 7
total_height_m: 10
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002242
sculpt: sculpt.py
anchor:
  lon: -95.47163628
  lat: 35.57646805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000019475ee2cde57c026eabb11ccc94140db3521ad31de57c09e34c3fccbc941409f7994a531de57c035064257c7c94140fb777de62cde57c0bebb3a6cc7c94140019475ee2cde57c026eabb11ccc94140
  bbox:
  - -95.471782
  - 35.5763959
  - -95.4714905
  - 35.5765402
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002242 — Oktaha School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1909 two-story school 32x70ft, rebuilt red brick on sandstone base after fire, solid balustraded porch 50ft across west front, extended eaves, third-story open balcony/dormer.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `272943b6-c08e-4fe9-8ae7-4359288878fc` v4, score 90.0, dist 0.0 m,
area 411 m², name None, sources Microsoft ML Buildings.
footprint 411m2 larger than 32x70ft core; capped
Anchor = footprint ring vertex-mean (-95.47163628, 35.57646805), never the NRHP point
(-95.47160340999994, 35.576423661000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22×30 m block on footprint axes (u at 90.6°, front +v),
   hip roof, eave 7 m / total 10 m.
2. Openings/features: 5 front / 7 side bays over 2 floor band(s); porch_balustrade,dormer,steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.36, 0.32, 0.3, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; dormer/gable window on front; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002242 Oktaha School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1909 two-story school 32x70ft, rebuilt red brick on sandstone base after fire, solid balustraded porch 50ft across west front, extended eaves, third-story open balcony/dormer. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are text-dominant and Model: 1. Massing: footprint-rooted 22×30 m block on footprint axes (u at 90.6°, front +v), hip roof, eave 7 m / total 10 m. 2. Openings/features: 5 front / 7 side bays over 2 floor band(s); porch_balustrade,dormer,steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.36, 0.32, 0.3, 1], water table, bands; le Match: score 90.0, dist 0.0 m, area 411 m², name None, sources Microsoft ML Buildings. footprint 411m2 larger than 32x70ft core; capped Anchor = footprint ring vertex-mean (-95.47163628, 35.57646805), never the NRHP point (-95.47160340999994, 35.576423661000035). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1909 two-story school 32x70ft, rebuilt red brick on sandstone base after fire, solid balustraded porch 50ft across west front, extended eaves, third-story open balcony/dormer. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo Stage-5 fix components: porch_gable, balcony, dormer, pilaster (evidence-supported: porch_gable, balcony, dormer; unsupported/generic: pilaster); triangles 1358->1492, bbox [33.8, 10, 23.2]->[33.8, 10, 23.2] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
