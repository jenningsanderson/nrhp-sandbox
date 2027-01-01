---
nrhp_ref: '96001486'
name: Sinclair Service Station
state: oklahoma
county: tulsa
city: Tulsa
address: 3501 E. 11th St.
gers_id: 24919055-9196-4191-a7d7-11752840face
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 7.0m score 33.0 area 123 - assumptive
  identity_held; Rossi Bros neighbour rejected. Awaiting independent judge.'
lon: -95.93786773
lat: 36.14827028
eave_height_m: 4.5
total_height_m: 6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001486
sculpt: sculpt.py
anchor:
  lon: -95.93786773
  lat: 36.14827028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe0461b804fc57c0aa5c4d43f9124240e6c292bc04fc57c026169dd1fb124240c7b71c5407fc57c0975bb5c6fb124240a959565007fc57c0b0613c39f9124240fe0461b804fc57c0aa5c4d43f9124240
  bbox:
  - -95.9379473
  - 36.1482307
  - -95.9377881
  - 36.1483099
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 7.0m score 33.0 area 123 -
    assumptive identity_held; Rossi Bros neighbour rejected. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001486 — Sinclair Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Sinclair Service Station: one-story stucco station, office + double-bay service garage, stepped/Art Deco parapet, canopy over pumps area, large garage doors, flat roof; photo looking north.

## Match decision

Chosen GERS `24919055-9196-4191-a7d7-11752840face` v4, score 33.0, dist 7.0 m,
area 122.6 m², sources ['Microsoft ML Buildings']. nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected.
Anchor = footprint ring vertex-mean (-95.93786773, 36.14827028), never the NRHP point [-95.93781760399997, 36.14816858100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-7.11,7.12] v[-4.31,4.31] m on footprint axes
   (u at 0.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.5 m / total 6 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; service/garage bay door with header on front; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 96001486 Sinclair Service Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Sinclair Service Station: one-story stucco station, office + double-bay service garage, stepped/Art Deco parapet, canopy over pumps area, large garage doors, flat roof; photo looking north. Model: 1. Massing: footprint-rooted rect u[-7.11,7.12] v[-4.31,4.31] m on footprint axes (u at 0.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 33.0, dist 7.0 m, area 122.6 m², sources ['Microsoft ML Buildings']. nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected. Anchor = footprint ring vertex-mean (-95.93786773, 36.14827028), never the NRHP point [-95.93781760399997, 36.14816858100005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 7.0m score 33.0 area 123 - assumptive identity_held; Rossi Bros neighbour rejected.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Sinclair Service Station: one-story stucco station, office + double-bay service garage, stepped/Art Deco parapet, canopy over pumps area, large garage doors, flat roof; photo looking Stage-5 fix components: canopy, service, parapet (evidence-supported: canopy, service, parapet; unsupported/generic: none); triangles 308->456, bbox [15.4, 5.6, 12.8]->[15.4, 5.6, 12.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
