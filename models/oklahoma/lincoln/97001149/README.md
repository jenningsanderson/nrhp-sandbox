---
nrhp_ref: '97001149'
name: Fairview School
state: oklahoma
county: lincoln
city: Meeker
address: 2.25 NNW of jct. of US 62 and OK 18
gers_id: 3b58c79c-a048-4181-9a6f-75245795dc78
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: assumptive nearest
  11.2m score28.8, identity_held'
lon: -96.90268273
lat: 35.536501
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001149
sculpt: sculpt.py
anchor:
  lon: -96.90268273
  lat: 35.536501
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000072a02c21c43958c0dd723ff1adc44140dcee8a85c63958c0b321a413aec44140f4476293c63958c01f268689abc441402a19a5f0c53958c0baea4b80abc4414012d7d6f4c53958c0324ff8b6aac4414072b73533c43958c0c1dbcd9daac4414072a02c21c43958c0dd723ff1adc44140
  bbox:
  - -96.9027451
  - 35.5364568
  - -96.9025958
  - 35.5365624
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: assumptive
    nearest 11.2m score28.8, identity_held'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001149 — Fairview School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Fairview School rectangular one-story side-gable polychromatic sandstone, south ribbon windows modernized, round-arch front entry gable hood brackets, brick chimney, double windows (photo).

## Match decision

Chosen GERS `3b58c79c-a048-4181-9a6f-75245795dc78` v4. assumptive nearest 11.2m score28.8, identity_held. Overture height 3.8969287872314453.
Anchor = footprint ring vertex-mean (-96.90268273, 35.53650100), never the NRHP point
(-96.90248622299998, 35.536417296000025).
Frame u at 0.0deg, model rect u -5.65..7.87 v -4.89..6.79, front S.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.4 m.
2. Openings/features: 6 front bays, 2 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.86, 0.82, 0.72, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest 11.2m score28.8, identity_held") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 97001149 Fairview School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.2m score28.8, identity_held
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Fairview School rectangular one-story side-gable polychromatic sandstone, south ribbon windows modernized, round-arch front entry gable hood brackets, brick chimney, double windows (photo). Model: 1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.4 m. 2. Openings/features: 6 front bays, 2 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34 Match: Chosen GERS `3b58c79c-a048-4181-9a6f-75245795dc78` v4. assumptive nearest 11.2m score28.8, identity_held. Overture height 3.8969287872314453. Anchor = footprint ring vertex-mean (-96.90268273, 35.53650100), never the NRHP point (-96.90248622299998, 35.536417296000025). Frame u at 0.0deg, model rect  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest 11.2m score28.8, identity_held
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
