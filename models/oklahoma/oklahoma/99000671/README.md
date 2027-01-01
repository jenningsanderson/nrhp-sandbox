---
nrhp_ref: '99000671'
name: Smith and Kernke Funeral Directors
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1401 NW 23rd St.
gers_id: 6bfd98c6-50ce-42a4-8692-f00a90065180
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; unjudged stage-3 candidate; Score
  29.8, dist 10.2 m nearest on NW 23rd; identity_held.
lon: -97.53463481
lat: 35.4935595
eave_height_m: 7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000671.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000671.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000671
sculpt: sculpt.py
anchor:
  lon: -97.53463481
  lat: 35.4935595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004a833694356258c081ea1f4432bf4140773a46683a6258c081ea1f4432bf4140e8de1edf396258c0afbb2f1d29bf41404818062c396258c02634492c29bf41404818062c396258c05776662728bf41409c645012376258c05776662728bf41409c645012376258c05ac5d10b2dbf4140382cb242366258c05ac5d10b2dbf4140382cb242366258c03c084b862dbf41404a833694356258c03c084b862dbf41404a833694356258c081ea1f4432bf4140
  bbox:
  - -97.5348149
  - 35.4934129
  - -97.5345202
  - 35.4937215
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; unjudged stage-3 candidate; Score
    29.8, dist 10.2 m nearest on NW 23rd; identity_held.
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000671 — Smith and Kernke Funeral Directors

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Mission/Spanish Colonial Revival stucco funeral home 1939, T plan: chapel wing plus two-story east-west work area, half-hexagon at junction, heavy sand stucco, red Spanish tile single gable over chapel and tile mansards on work area, flat remainder, steel casements/cast-stone sills, art-glass principal window.

## Match decision

Chosen GERS `6bfd98c6-50ce-42a4-8692-f00a90065180` v2, score 29.8, dist 10.2 m,
area 700.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held.
Anchor = footprint ring vertex-mean (-97.53463481, 35.49355950), never the NRHP point
(-97.53491848999994, 35.49364412600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.7×34.1 m block (u at 0°, front at +v), roof form per nomination/photo.
2. Openings/features: 8 front bays, 5 side bays, 2 floor(s), arch openings, centred entry.
3. Refinement: documented features (tshape,sign); sign lettering not modelled.

Heights eave 7 m / total 9.2 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("identity/footprint held: Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 99000671 Smith and Kernke Funeral Directors
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Mission/Spanish Colonial Revival stucco funeral home 1939, T plan: chapel wing plus two-story east-west work area, half-hexagon at junction, heavy sand stucco, red Spanish tile single gable over chapel and tile mansards on work area, flat remainder, steel casements/cast-stone sills, art-glass principal window. Model: 1. Massing: footprint-rooted 26.7×34.1 m block (u at 0°, front at +v), roof form per nomination/photo. 2. Openings/features: 8 front bays, 5 side bays, 2 floor(s), arch openings, centred entry. 3. Refinement: documented features (tshape,sign); sign lettering not modelled. Match: score 29.8, dist 10.2 m, area 700.5 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held. Anchor = footprint ring vertex-mean (-97.53463481, 35.49355950), never the NRHP point (-97.53491848999994, 35.49364412600005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: Score 29.8, dist 10.2 m nearest on NW 23rd; identity_held.
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Mission/Spanish Colonial Revival stucco funeral home 1939, T plan: chapel wing plus two-story east-west work area, half-hexagon at junction, heavy sand stucco, red Spanish tile single gable over chapel and tile mansards on work area, flat remainder, steel casements/cast-stone sills, art-glass principal Stage-5 fix components: parapet (evidence-supported: parapet; unsupported/generic: none); triangles 1512->1516, bbox [27.4, 9.2, 34.8]->[27.4, 9.2, 34.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
