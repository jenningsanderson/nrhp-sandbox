---
nrhp_ref: '100004174'
name: Ponca City Power Plant
state: oklahoma
county: kay
city: Ponca City
address: 1420 N. Union St.
gers_id: 5beaef7d-df42-4589-9ff1-1ec004243f0c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.08585308
lat: 36.71970316
eave_height_m: 11.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004174
sculpt: sculpt.py
anchor:
  lon: -97.08585308
  lat: 36.71970316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f4233438804558c0d3bce3141d5c42409504f236804558c02b5899df1f5c42408d49dae8774558c0315d88d51f5c42403a4b7fe5774558c09e84888a275c42403a26e6b4824558c0c2fe4696275c4240e1229cbb824558c0940d1071185c424018cfa0a17f4558c0410fb56d185c424024f0879f7f4558c03ffd0c141d5c4240f4233438804558c0d3bce3141d5c4240
  bbox:
  - -97.0861043
  - 36.7194955
  - -97.0854429
  - 36.7199581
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

# 100004174 — Ponca City Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Classical Revival brick power plant flat roof parapet stone entablature, appears 3 stories+basement, east facade recessed ends wider center 3 bays paired 9-light windows third story, huge 2-story steel multilight industrial windows second story, brick pilasters cast stone capitals, carved name band (lettering not modelled).
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `5beaef7d-df42-4589-9ff1-1ec004243f0c` v4, score 56.6, dist 3.8 m,
area 1923.7 m², sources ['Microsoft ML Buildings']. score 56.6 dist 3.8 area 1924 polygon-overlap 0.68 merged/partial; plant block modelled inside rect. identity merged flag.
Anchor = footprint ring vertex-mean (-97.08585308, 36.71970316), never the NRHP point [-97.08614680012111, 36.71954274407003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-22.36,36.53] v[-22.97,28.12] m on footprint axes
   (u at -0.2°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11.0 m / total 12.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("footprint merged:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004174 Ponca City Power Plant
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint merged:
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Classical Revival brick power plant flat roof parapet stone entablature, appears 3 stories+basement, east facade recessed ends wider center 3 bays paired 9-light windows third story, huge 2-story steel multilight industrial windows second story, brick pilasters cast stone capitals, carved name band (lettering not modelled). Model: 1. Massing: footprint-rooted rect u[-22.36,36.53] v[-22.97,28.12] m on footprint axes (u at -0.2°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 56.6, dist 3.8 m, area 1923.7 m², sources ['Microsoft ML Buildings']. score 56.6 dist 3.8 area 1924 polygon-overlap 0.68 merged/partial; plant block modelled inside rect. identity merged flag. Anchor = footprint ring vertex-mean (-97.08585308, 36.71970316), never the NRHP point [-97.0861468001 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: footprint merged:
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Classical Revival brick power plant flat roof parapet stone entablature, appears 3 stories+basement, east facade recessed ends wider center 3 bays paired 9-light windows third story, huge 2-story steel multilight industrial windows second story, Stage-5 fix components: parapet, arches, pilaster, sign (evidence-supported: parapet, arches, pilaster, sign; unsupported/generic: none); triangles 588->674, bbox [53.2, 16.0, 51.3]->[59.0, 16.0, 51.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
