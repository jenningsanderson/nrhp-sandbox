---
nrhp_ref: '80003284'
name: Elks Lodge Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 401 N. Harvey St.
gers_id: caef5523-8efd-4df7-8d7e-fdc375d9ca98
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.5196714
lat: 35.4711877
eave_height_m: 19
total_height_m: 20
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003284
sculpt: sculpt.py
anchor:
  lon: -97.5196714
  lat: 35.4711877
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006dbb1aea416158c0895869f750bc41409b3347fb446158c01e46521c51bc4140e327c412456158c02cd8a1f54bbc4140bb75a334406158c07a75e9ba4bbc41402da4b217406158c0533f6f2a52bc41405b7e3be4416158c071b43e4052bc41406dbb1aea416158c0895869f750bc4140
  bbox:
  - -97.5198409
  - 35.4710611
  - -97.5195369
  - 35.4712601
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003284 — Elks Lodge Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Five-story limestone Italian Renaissance (projected twelve), 105x144 ft; ground cut-limestone openings with flattened arches, second-floor double-arched windows with red-tile arch fill, medallions and wrought-iron balconies, third rectangular windows, massive architrave/cornice above third, two plainer top floors.

## Match decision

Chosen GERS `caef5523-8efd-4df7-8d7e-fdc375d9ca98` v3, score 90.0, dist 0.0 m,
area 511.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Footprint much smaller than 105x144 ft nomination; modelled on footprint, flagged too-small.
Anchor = footprint ring vertex-mean (-97.51967140, 35.47118770), never the NRHP point
(-97.51967757499995, 35.471099233000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.0×27.6 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 5 front bays, 4 side bays, 5 floor(s), arch openings, centred entry.
3. Refinement: documented features (cornice,midcornice,balcony); sign lettering not modelled.

Heights eave 19 m / total 20 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("footprint too-small per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003284 Elks Lodge Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Five-story limestone Italian Renaissance (projected twelve), 105x144 ft; ground cut-limestone openings with flattened arches, second-floor double-arched windows with red-tile arch fill, medallions and wrought-iron balconies, third rectangular windows, massive architrave/cornice above third, two plainer top floors. Model: 1. Massing: footprint-rooted 22.0×27.6 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 5 front bays, 4 side bays, 5 floor(s), arch openings, centred entry. 3. Refinement: documented features (cornice,midcornice,balcony); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 511.6 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Footprint much smaller than 105x144 ft nomination; modelled on footprint, flagged too-small. Anchor = footprint ring vertex-mean (-97.51967140, 35.47118770), never the NRHP point (-97.519 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Five-story limestone Italian Renaissance (projected twelve), 105x144 ft; ground cut-limestone openings with flattened arches, second-floor double-arched windows with red-tile arch fill, medallions and wrought-iron balconies, third rectangular windows, massive architrave/cornice above third, two plainer top Stage-5 fix components: arches (evidence-supported: arches; unsupported/generic: none); triangles 2800->2874, bbox [28.3, 20.0, 22.4]->[28.3, 20.0, 22.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
