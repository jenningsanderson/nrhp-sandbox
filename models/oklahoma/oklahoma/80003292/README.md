---
nrhp_ref: '80003292'
name: Tradesman's National Bank Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 101 N. Broadway St.
gers_id: 460bce73-f658-47b6-9258-11df9123257d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51476983
lat: 35.46801566
eave_height_m: 36
total_height_m: 37.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003292
sculpt: sculpt.py
anchor:
  lon: -97.51476983
  lat: 35.46801566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000050615bf5ef6058c0c0249529e6bb4140df1b4300f06058c08c54cecdedbb4140592b7f63f46058c0ebb82b05eebb4140d604acb0f46058c01610ff55ecbb41401e1032daf46058c098e5a1a5e1bb4140a992b712f06058c0a4c16d6de1bb414050615bf5ef6058c0c0249529e6bb4140
  bbox:
  - -97.5149446
  - 35.467817
  - -97.5146459
  - 35.4682013
publishable: false
footprint_problem: too-big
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

# 80003292 — Tradesman's National Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ten-story modified Sullivanesque/Italian Ionic, 60x90 ft, NW Main/Broadway; rusticated limestone base two floors with pilasters/lintels and belt course, seven middle floors vertically aligned grouped windows, projecting eave with floral/sunburst, dentils and exposed beams.

## Match decision

Chosen GERS `460bce73-f658-47b6-9258-11df9123257d` v2, score 90.0, dist 0.0 m,
area 1097.5 m², candidate name None, sources ['OpenStreetMap'].
Footprint larger than 60x90 ft; modelled documented-size corner portion, flagged oversize.
Anchor = footprint ring vertex-mean (-97.51476983, 35.46801566), never the NRHP point
(-97.51483232599998, 35.467884248000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×19.0 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 6 front bays, 5 side bays, 10 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,baseband); sign lettering not modelled.

Heights eave 36 m / total 37.5 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("footprint too-big per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003292 Tradesman's National Bank Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ten-story modified Sullivanesque/Italian Ionic, 60x90 ft, NW Main/Broadway; rusticated limestone base two floors with pilasters/lintels and belt course, seven middle floors vertically aligned grouped windows, projecting eave with floral/sunburst, dentils and exposed beams. Model: 1. Massing: footprint-rooted 27.6×19.0 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 6 front bays, 5 side bays, 10 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,baseband); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 1097.5 m², candidate name None, sources ['OpenStreetMap']. Footprint larger than 60x90 ft; modelled documented-size corner portion, flagged oversize. Anchor = footprint ring vertex-mean (-97.51476983, 35.46801566), never the NRHP point (-97.51483232599998, 35.46788424800 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ten-story modified Sullivanesque/Italian Ionic, 60x90 ft, NW Main/Broadway; rusticated limestone base two floors with pilasters/lintels and belt course, seven middle floors vertically aligned grouped windows, projecting eave with floral/sunburst, dentils and exposed Stage-5 fix components: pilaster (evidence-supported: pilaster; unsupported/generic: none); triangles 3100->3106, bbox [19.2, 37.5, 27.9]->[19.3, 37.5, 27.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
