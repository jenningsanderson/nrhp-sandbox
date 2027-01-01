---
nrhp_ref: '83002105'
name: Oklahoma Hardware Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 27 E. California Ave.
gers_id: c9b7d20d-08f4-4f0f-b066-94909ca76332
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51102516
lat: 35.46563708
eave_height_m: 16
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002105
sculpt: sculpt.py
anchor:
  lon: -97.51102516
  lat: 35.46563708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004938e3eab66058c0e9a4ad0095bb4140b75f3e59b16058c0967840d994bb4140e1b0d936b16058c06c2ae67ba1bb414073897ec8b66058c054162aa4a1bb41404938e3eab66058c0e9a4ad0095bb4140
  bbox:
  - -97.5111644
  - 35.46548
  - -97.5108163
  - 35.4658704
publishable: false
footprint_problem: merged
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
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002105 — Oklahoma Hardware Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Four-story red-brick Oklahoma Hardware, south/east facades stacked triple-window bays with shallow arches and pilasters, ground awnings, basement vents, double corner entry with columns/signs, NE loading dock, upper identical triple bays (centre double-sash, outer single), OKLAHOMA HARDWARE CO. sign band.

## Match decision

Chosen GERS `c9b7d20d-08f4-4f0f-b066-94909ca76332` v1, score 37.7, dist 2.3 m,
area 1314.1 m², candidate name 'University of Central Oklahoma', sources ['OpenStreetMap'].
Duplicate GERS with Merchants: merged footprint; modelled eastern half only, flagged merged/shared.
Anchor = footprint ring vertex-mean (-97.51102516, 35.46563708), never the NRHP point
(-97.51079551499998, 35.46567077200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.8×43.2 m block (u at -180°, front at +v), roof form per nomination/photo.
2. Openings/features: 4 front bays, 8 side bays, 4 floor(s), arch openings, centred entry.
3. Refinement: documented features (sign,awnings,cornerdoor); sign lettering not modelled.

Heights eave 16 m / total 17 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): service/garage bay door with header on front; pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint merged per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002105 Oklahoma Hardware Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four-story red-brick Oklahoma Hardware, south/east facades stacked triple-window bays with shallow arches and pilasters, ground awnings, basement vents, double corner entry with columns/signs, NE loading dock, upper identical triple bays (centre double-sash, outer single), OKLAHOMA HARDWARE CO. sign band. Model: 1. Massing: footprint-rooted 15.8×43.2 m block (u at -180°, front at +v), roof form per nomination/photo. 2. Openings/features: 4 front bays, 8 side bays, 4 floor(s), arch openings, centred entry. 3. Refinement: documented features (sign,awnings,cornerdoor); sign lettering not modelled. Match: score 37.7, dist 2.3 m, area 1314.1 m², candidate name 'University of Central Oklahoma', sources ['OpenStreetMap']. Duplicate GERS with Merchants: merged footprint; modelled eastern half only, flagged merged/shared. Anchor = footprint ring vertex-mean (-97.51102516, 35.46563708), never the NRHP poin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint merged per README match record; modelled portion/identity needs footprint verification
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four-story red-brick Oklahoma Hardware, south/east facades stacked triple-window bays with shallow arches and pilasters, ground awnings, basement vents, double corner entry with columns/signs, NE loading dock, upper identical triple bays (centre double-sash, outer single), OKLAHOMA HARDWARE CO. sign Stage-5 fix components: service, pilaster, sign, reveals (evidence-supported: service, pilaster, sign, reveals; unsupported/generic: none); triangles 3128->3176, bbox [16.0, 17.3, 44.2]->[16.0, 17.3, 44.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
