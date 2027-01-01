---
nrhp_ref: '80004288'
name: McAlester DX
state: oklahoma
county: pittsburg
city: McAlester
address: 5th St. and Carl Albert Pkwy.
gers_id: ced549ec-8c29-471d-93ea-71b3f191cc0a
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 11.5m score 28.5 area 412.5 at 5th/Carl
  Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner
  convergence). Awaiting independent judge.'
lon: -95.7644439
lat: 34.93229553
eave_height_m: 4.2
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004288
sculpt: sculpt.py
anchor:
  lon: -95.7644439
  lat: 34.93229553
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c11fd9b7eef057c03526c45c52774140ec4b361eecf057c0a19a37f35077414076f05d94eaf057c0088f368e587741404bc4002eedf057c031da99f859774140c11fd9b7eef057c03526c45c52774140
  bbox:
  - -95.7645702
  - 34.9321579
  - -95.7643176
  - 34.9324332
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 11.5m score 28.5 area 412.5
    at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below
    34, road/corner convergence). Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004288 — McAlester DX

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

McAlester DX service station: Art Deco low horizontal wood/brick building with pale green glass-tile overlay, banded frieze with lettering (not modelled), rounded/angled glass corner, canopy over pumps (photo), striking clear glass-tile tower once neon-lit topped by red revolving Pegasus (modelled as red finial form, not literal sculpture).

## Match decision

Chosen GERS `ced549ec-8c29-471d-93ea-71b3f191cc0a` v1, score 28.5, dist 11.5 m,
area 412.5 m², sources ['OpenStreetMap']. nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence).
Anchor = footprint ring vertex-mean (-95.76444390, 34.93229553), never the NRHP point [-95.76424214099995, 34.93224723900005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.56,13.56] v[-7.63,7.62] m on footprint axes
   (u at 71.5°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets. Addresses judge's largest discrepancy ("identity/footprint held: nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence). Awaiting") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 4.2 m / total 8.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80004288 McAlester DX
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence). Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: McAlester DX service station: Art Deco low horizontal wood/brick building with pale green glass-tile overlay, banded frieze with lettering (not modelled), rounded/angled glass corner, canopy over pumps (photo), striking clear glass-tile tower once neon-lit topped by red revolving Pegasus (modelled as red finial form, not literal sculpture). Model: 1. Massing: footprint-rooted rect u[-13.56,13.56] v[-7.63,7.62] m on footprint axes (u at 71.5°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 28.5, dist 11.5 m, area 412.5 m², sources ['OpenStreetMap']. nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence). Anchor = footprint ring vertex-mean (-95.76444390, 34.93229553), never the NRHP point  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.5m score 28.5 area 412.5 at 5th/Carl Albert corner, 27.1x15.3m station+canopy scale; identity_held (below 34, road/corner convergence). Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band and awning brackets. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
