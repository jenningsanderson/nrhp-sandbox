---
nrhp_ref: '76001565'
name: Marland-Paris House
state: oklahoma
county: kay
city: Ponca City
address: 1000 E. Grand
gers_id: 0bbca60b-a684-4ebd-b1fc-119081d1e5e5
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: nearest score 20.2
  dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame
  subset. NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris
  House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse;
  photo 2-story white stucco low hipped tile roof dormer/upper section full porch/loggia
  front symmetrical windows. Awaiting independent judge.'
lon: -97.07141452
lat: 36.70279965
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001565
sculpt: sculpt.py
anchor:
  lon: -97.07141452
  lat: 36.70279965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000935d1f8c8e4458c054cd075ff35942409346167a8e4458c0706479b2f6594240b7eb4a708f4458c0bd5de5bff6594240998d846c8f4458c052031775f7594240f808ebb58f4458c03ac14879f759424045eb4db18f4458c0b14dcf60f8594240d86a6a34944458c04b6eb99ff859424055e87239944458c09925a6b0f7594240fb404d88944458c081e3d7b4f7594240ae5eea8c944458c082cf6adcf65942409ca8a5b9954458c022c731edf6594240724001ca954458c0d70748eaf35942403714e3a1944458c0cbcf57daf3594240c0b2d2a4944458c08956934cf3594240b5ae2c2c934458c095607138f3594240d20cf32f934458c0aebce47ff2594240da5fd108914458c0548b8862f2594240f1a19f04914458c0b3a72e2af3594240da7c128e8f4458c0bfb10c16f3594240b1fd648c8f4458c0a1c6736cf3594240935d1f8c8e4458c054cd075ff3594240
  bbox:
  - -97.0716424
  - 36.7027095
  - -97.0711961
  - 36.7028999
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held: nearest
    score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled
    inside frame subset. NPS Text+Photos digitized, Section 7 read, photos viewed.
    1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced
    gardens/greenhouse; photo 2-story white stucco low hipped tile roof dormer/upper
    section full porch/loggia front symmetrical windows. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001565 — Marland-Paris House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story white stucco low hipped tile roof dormer/upper section full porch/loggia front symmetrical windows.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `0bbca60b-a684-4ebd-b1fc-119081d1e5e5` v2, score 20.2, dist 19.8 m,
area 642.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset.
Anchor = footprint ring vertex-mean (-97.07141452, 36.70279965), never the NRHP point [-97.07163655999994, 36.70306328700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-20.17,19.33] v[-9.78,10.68] m on footprint axes
   (u at -1.9°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.4 m / total 10.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset. NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story whi") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001565 Marland-Paris House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset. NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story whi
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story white stucco low hipped tile roof dormer/upper section full porch/loggia front symmetrical windows. Model: 1. Massing: footprint-rooted rect u[-20.17,19.33] v[-9.78,10.68] m on footprint axes (u at -1.9°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 20.2, dist 19.8 m, area 642.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset. Anchor = footprint ring vertex-mean (-97.07141452, 36.70279965), never the NRHP poin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 20.2 dist 19.8 area 642 incl terraces/greenhouse/grounds; house modelled inside frame subset. NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story whi
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. 1914-16 Marland-Paris House 22-room white stucco Spanish style tile roof terraced gardens/greenhouse; photo 2-story white stucco low hipped tile roof dormer/upper section full porch/loggia front symmetrical windows. Cache: `cache-ok7-1/` (NPS PDFs fetched Stage-5 fix components: porch_gable, arches, dormer (evidence-supported: porch_gable, arches, dormer; unsupported/generic: none); triangles 776->872, bbox [27.7, 11.0, 21.4]->[31.6, 11.0, 23.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
