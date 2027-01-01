---
nrhp_ref: '82003694'
name: Walcourt Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1401 Walnut Ave., NE
gers_id: bdcc0254-ab7a-4ac6-8a8c-c6bdd9bafbde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.50905208
lat: 35.48280809
eave_height_m: 8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003694.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003694.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003694
sculpt: sculpt.py
anchor:
  lon: -97.50905208
  lat: 35.48280809
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c6302768936058c09bda6333d1bd4140955bff53966058c0c5591135d1bd41401efaee56966058c0c436f3f5c6bd41400809ac77936058c09ab745f4c6bd41407349d576936058c00434b67cc9bd41404307b87b946058c099f38c7dc9bd4140e4e7757a946058c001da56b3cebd414091909268936058c06d1a80b2cebd4140c6302768936058c09bda6333d1bd4140
  bbox:
  - -97.509176
  - 35.4826341
  - -97.508997
  - 35.482947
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

# 82003694 — Walcourt Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red-brick C-plan apartment, 111 ft N-S x 57 ft, cast stone contrasting Flemish-bond brick at openings/Tudor arches/corners, oriel on NE wing, stacked bays SE wing, east veranda entrance, parapet gables with copper flashing, steep diamond-shingle roof. Photo: steep gabled wings, arched ground openings.

## Match decision

Chosen GERS `bdcc0254-ab7a-4ac6-8a8c-c6bdd9bafbde` v2, score 90.0, dist 0.0 m,
area 452.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Top candidate with margin; form/address converge.
Anchor = footprint ring vertex-mean (-97.50905208, 35.48280809), never the NRHP point
(-97.50910228899994, 35.48277982400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.6×16.2 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 4 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (baywindow,porch); sign lettering not modelled.

Heights eave 8 m / total 10.8 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003694 Walcourt Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story red-brick C-plan apartment, 111 ft N-S x 57 ft, cast stone contrasting Flemish-bond brick at openings/Tudor arches/corners, oriel on NE wing, stacked bays SE wing, east veranda entrance, parapet gables with copper flashing, steep diamond-shingle roof. Photo: steep gabled wings, arched ground openings. Model: 1. Massing: footprint-rooted 34.6×16.2 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 4 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (baywindow,porch); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 452.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Top candidate with margin; form/address converge. Anchor = footprint ring vertex-mean (-97.50905208, 35.48280809), never the NRHP point (-97.50910228899994, 35.48277982400003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story red-brick C-plan apartment, 111 ft N-S x 57 ft, cast stone contrasting Flemish-bond brick at openings/Tudor arches/corners, oriel on NE wing, stacked bays SE wing, east veranda entrance, parapet gables with copper flashing, steep diamond-shingle roof. Photo: steep gabled wings, arched ground Stage-5 fix components: balcony, parapet, arches, pilaster (evidence-supported: balcony, parapet, arches; unsupported/generic: pilaster); triangles 1420->1670, bbox [18.6, 10.8, 35.4]->[18.6, 10.8, 35.4] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
