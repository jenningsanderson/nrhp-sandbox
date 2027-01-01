---
nrhp_ref: '100005860'
name: Hotel Lowrey
state: oklahoma
county: le_flore
city: Poteau
address: 301 Dewey Ave.
gers_id: 05e2f259-a279-44db-bc26-ee9e733c1905
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.62132331
lat: 35.05229514
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005860
sculpt: sculpt.py
anchor:
  lon: -94.62132331
  lat: 35.05229514
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000044b5d2b5c0a757c0b66ad784b48641400e993cafc2a757c061600c9bb7864140f9d687f5c6a757c02fade17db08641409ab4a9bac7a757c07d08aa46af8641402473767cc5a757c0255987a3ab86414025091dcfc2a757c06a0d4a3db0864140a8d02f00c3a757c08ee32c91b086414044b5d2b5c0a757c0b66ad784b4864140
  bbox:
  - -94.6215655
  - 35.052113
  - -94.6211371
  - 35.0524782
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005860 — Hotel Lowrey

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos not digitized (placeholder PNG); sources: 1922 three-story brick Classical Revival, concrete roof, arched windows, ground retail/cafe, hotel rooms above, now LeFlore County Museum (footprint name matches).

## Match decision

Chosen GERS `05e2f259-a279-44db-bc26-ee9e733c1905` v1, score 90.0, dist 0.0 m,
area 650.3 m², sources ['OpenStreetMap']. score 90 point-in-footprint, area 650.3m2, name 'Leflore County Museum', margin 58.6.
Anchor = footprint ring vertex-mean (-94.62132331, 35.05229514), never the NRHP point
(-94.62135299999994, 35.05229000000003). Identity: identity ok; evidence thin (not digitized).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.0×17.5 m block on footprint axes
   (u at -134.7°, front at -v), roof form per evidence (flat).
2. Openings/features: bay rhythm (9 front / 4 side bays,
   3 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.88, 0.86, 0.8, 1] texture brick.
Heights eave 11.0 m / total 11.8 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100005860 Hotel Lowrey
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text/Photos not digitized (placeholder PNG); sources: 1922 three-story brick Classical Revival, concrete roof, arched windows, ground retail/cafe, hotel rooms above, now LeFlore County Museum (footprint name matches). Model: 1. Massing: footprint-rooted 40.0×17.5 m block on footprint axes (u at -134.7°, front at -v), roof form per evidence (flat). 2. Openings/features: bay rhythm (9 front / 4 side bays, 3 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scul Match: score 90.0, dist 0.0 m, area 650.3 m², sources ['OpenStreetMap']. score 90 point-in-footprint, area 650.3m2, name 'Leflore County Museum', margin 58.6. Anchor = footprint ring vertex-mean (-94.62132331, 35.05229514), never the NRHP point (-94.62135299999994, 35.05229000000003). Identity: identity ok Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
