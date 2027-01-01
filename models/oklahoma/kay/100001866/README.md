---
nrhp_ref: '100001866'
name: Attucks Community Center
state: oklahoma
county: kay
city: Ponca City
address: 1001 S 12th St.
gers_id: f23e67d1-8427-411c-a9c7-73d510ac95be
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.06937878
lat: 36.69315595
eave_height_m: 7.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001866.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001866.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001866
sculpt: sculpt.py
anchor:
  lon: -97.06937878
  lat: 36.69315595
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cc7c073f714458c0c974e8f4bc5842402b9c4940714458c0657330f6b9584240dc93d112754458c0b9718bf9b958424006137f14754458c08ceb2983b45842401b26bfea6d4458c07aae4a7db4584240f1a611e96d4458c042f971eab9584240987219926e4458c042f971eab95842403953d7906e4458c00a3664f2bc584240cc7c073f714458c0c974e8f4bc584240
  bbox:
  - -97.069646
  - 36.6930081
  - -97.0692084
  - 36.6932665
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

# 100001866 — Attucks Community Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1- and 2-story brick Attucks school/community center, rectangular, 1-story classroom wing flat roof/parapet fronting S 12th, attached 2-story auditorium/gym low front-gable membrane roof vertical metal siding gable, Collegiate Gothic centered projecting entry arched doorway, cut stone banding, symmetrical bays, banded metal windows.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `f23e67d1-8427-411c-a9c7-73d510ac95be` v4, score 90.0, dist 0.0 m,
area 866.1 m², sources ['Microsoft ML Buildings']. score 90 point-in area 866; confident.
Anchor = footprint ring vertex-mean (-97.06937878, 36.69315595), never the NRHP point [-97.06939399999999, 36.69310600000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-23.82,15.2] v[-16.31,12.21] m on footprint axes
   (u at -0.1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 9.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001866 Attucks Community Center
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1- and 2-story brick Attucks school/community center, rectangular, 1-story classroom wing flat roof/parapet fronting S 12th, attached 2-story auditorium/gym low front-gable membrane roof vertical metal siding gable, Collegiate Gothic centered projecting entry arched doorway, cut stone banding, symmetrical bays, banded metal windows. Model: 1. Massing: footprint-rooted rect u[-23.82,15.2] v[-16.31,12.21] m on footprint axes (u at -0.1°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 866.1 m², sources ['Microsoft ML Buildings']. score 90 point-in area 866; confident. Anchor = footprint ring vertex-mean (-97.06937878, 36.69315595), never the NRHP point [-97.06939399999999, 36.69310600000006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1- and 2-story brick Attucks school/community center, rectangular, 1-story classroom wing flat roof/parapet fronting S 12th, attached 2-story auditorium/gym low front-gable membrane roof vertical metal siding gable, Collegiate Gothic centered Stage-5 fix components: parapet, arches, pilaster, transom_sill (evidence-supported: parapet, arches; unsupported/generic: pilaster, transom_sill); triangles 590->678, bbox [39.5, 9.5, 29.8]->[39.5, 9.5, 29.8] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
