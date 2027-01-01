---
nrhp_ref: '100006622'
name: Clem and Cliff Filling Station
state: oklahoma
county: kay
city: Ponca City
address: 220 South 4th St.
gers_id: e434e65b-c7c1-4dbe-8d30-22d07921a663
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: score 33.7 dist
  6.3 area 175 nearest, next 307m; corner-station convergence, just below 34 threshold.
  NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish Colonial
  Revival Clem and Cliff filling station, one-story blond brick red brick trim red
  ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy
  inferred, flagged. Awaiting independent judge.'
lon: -97.08024932
lat: 36.70175786
eave_height_m: 4.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006622
sculpt: sculpt.py
anchor:
  lon: -97.08024932
  lat: 36.70175786
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000006483481224558c08fea2a93d0594240a711e96d224558c02f7a5d75d35942406c5b94d9204558c09487855ad359424049e1d5cd204558c034a7261cd55942408e0efe34244558c0e609df56d5594240b288bc40244558c0b22a6794d3594240acb47ba8234558c0b72f568ad35942400bebc6bb234558c018a023a8d059424006483481224558c08fea2a93d0594240
  bbox:
  - -97.0803377
  - 36.7016777
  - -97.0801272
  - 36.7018231
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held: score
    33.7 dist 6.3 area 175 nearest, next 307m; corner-station convergence, just below
    34 threshold. NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish
    Colonial Revival Clem and Cliff filling station, one-story blond brick red brick
    trim red ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy
    inferred, flagged. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006622 — Clem and Cliff Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish Colonial Revival Clem and Cliff filling station, one-story blond brick red brick trim red ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy inferred, flagged.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `e434e65b-c7c1-4dbe-8d30-22d07921a663` v4, score 33.7, dist 6.3 m,
area 175.4 m², sources ['Microsoft ML Buildings']. identity_held: score 33.7 dist 6.3 area 175 nearest, next 307m; corner-station convergence, just below 34 threshold.
Anchor = footprint ring vertex-mean (-97.08024932, 36.70175786), never the NRHP point [-97.08035999999998, 36.701644000000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-7.93,10.62] v[-8.79,6.89] m on footprint axes
   (u at -2.4°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.4 m / total 5.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006622 Clem and Cliff Filling Station
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish Colonial Revival Clem and Cliff filling station, one-story blond brick red brick trim red ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy inferred, flagged. Model: 1. Massing: footprint-rooted rect u[-7.93,10.62] v[-8.79,6.89] m on footprint axes (u at -2.4°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 33.7, dist 6.3 m, area 175.4 m², sources ['Microsoft ML Buildings']. identity_held: score 33.7 dist 6.3 area 175 nearest, next 307m; corner-station convergence, just below 34 threshold. Anchor = footprint ring vertex-mean (-97.08024932, 36.70175786), never the NRHP point [-97.08035999999998, 3 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1938 Mission/Spanish Colonial Revival Clem and Cliff filling station, one-story blond brick red brick trim red ceramic tile visor roofs, corner lot parapets, house-type station. Openings/canopy inferred, flagged. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially Stage-5 fix components: canopy, parapet, arch (evidence-supported: canopy, parapet, arch; unsupported/generic: none); triangles 376->564, bbox [19.1, 6.2, 16.1]->[20.2, 6.2, 16.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
