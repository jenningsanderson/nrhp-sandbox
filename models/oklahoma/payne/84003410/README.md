---
nrhp_ref: '84003410'
name: Payne County Courthouse
state: oklahoma
county: payne
city: Stillwater
address: 606 S. Husband St.
gers_id: c8238d90-6fa5-483a-82ec-3d99847ec9aa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged footprint
lon: -97.06069447
lat: 36.11513556
eave_height_m: 15.5
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003410
sculpt: sculpt.py
anchor:
  lon: -97.06069447
  lat: 36.11513556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d000000540c46dbe74358c08f0c8343b90e4240291197d2e94358c09b447353b90e42407c0ff2d5e94358c02a5206b3ae0e42402d2c13d9e24358c0f49a68a1ae0e42406e0498e8e24358c0e91505b0b70e4240c8abbd99e24358c05ae55311b80e4240f701486de24358c0adc909c9b80e4240a431ff8de24358c0dd611399b90e4240df60b9efe24358c00c70e6fcb90e4240f3aca415df4358c08f4e0240ba0e4240702aad1adf4358c0be141e34bb0e424041eec792de4358c0767cc564bb0e424005a8041fde4358c0f9122a38bc0e424029c69ee2dd4358c0e140ed5cbd0e42402fcb8dd8dd4358c0579f6120be0e42409a39c9fbdd4358c0b09c73a6bf0e42401d5d0075de4358c0f19f6ea0c00e4240db3cc4f5de4358c09d595c2dc10e4240db3cc4f5de4358c0de2e4503c20e424021675023e34358c079211d1ec20e4240aad72d02e34358c03f29498dbf0e42403e9468c9e34358c08c22b59abf0e42403e9468c9e34358c01a7b40eac00e42406da23b2de44358c01a7b40eac00e4240c1a09630e44358c03dc1b45ec20e4240385ecb75e44358c03dc1b45ec20e424061dd7877e44358c0964e35c4c20e42407da2fceee74358c0fc5b5da9c20e4240540c46dbe74358c08f0c8343b90e4240
  bbox:
  - -97.0611472
  - 36.1147043
  - -97.0604154
  - 36.1153188
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged footprint
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003410 — Payne County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held merged footprint. No judge scores claimed; awaiting independent judge.

## Evidence

Payne County Courthouse red brick and stone, rusticated stone ground floor, semicircular east front projecting approx 20ft, half-round Ionic pilasters separating 2nd/3rd floor bays, stone frieze with PAYNE COUNTY COURTHOUSE lettering, modillioned cornice, attic story with paired brick pilasters and stone plaques on curved section. Text read, photo viewed. Footprint includes later additions/block.

## Match decision

Chosen GERS `c8238d90-6fa5-483a-82ec-3d99847ec9aa` v2, score 56.9, dist 7.6 m,
area 2861.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named candidate score56.9 dist7.6m area2861.4 66x68m merged courthouse block; historic courthouse modelled central/east - identity_held merged.
Anchor = footprint ring vertex-mean (-97.06069447, 36.11513556), never the NRHP point
(-97.06066927199998, 36.115366649000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 86.8×70.8 m block on footprint axes
   (u at 216.7°, front at +v bearing 90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 15.5 m / total 17.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled); vertical reveal strips and string course separating merged/addition masses on the front; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: curved merged mass with windows floating below facade; courthouse portico/steps weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003410 Payne County Courthouse
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2/2.5/3.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: render: curved merged mass with windows floating below facade; courthouse portico/steps weak
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Payne County Courthouse red brick and stone, rusticated stone ground floor, semicircular east front projecting approx 20ft, half-round Ionic pilasters separating 2nd/3rd floor bays, stone frieze with PAYNE COUNTY COURTHOUSE lettering, modillioned cornice, attic story with paired brick pilasters and stone plaques on curved section. Text read, photo viewed. Footprint includes later additions/block. Model: 1. Massing: footprint-rooted 86.8×70.8 m block on footprint axes (u at 216.7°, front at +v bearing 90°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 56.9, dist 7.6 m, area 2861.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named candidate score56.9 dist7.6m area2861.4 66x68m merged courthouse block; historic courthouse modelled central/east - identity_held merged. Anchor = footprint ring vertex-mean (-97.06069447, 36.11513556) Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2/3/3.5/2.5 = 2.70
Verdict: HELD
Largest discrepancy: render: curved merged mass with windows floating below facade; courthouse portico/steps weak
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Payne County Courthouse red brick and stone, rusticated stone ground floor, semicircular east front projecting approx 20ft, half-round Ionic pilasters separating 2nd/3rd floor bays, stone frieze with PAYNE COUNTY COURTHOUSE lettering, modillioned cornice, attic story with paired brick pilasters and stone plaques on Stage-5 fix components: pilaster, sign, reveals, transom_sill (evidence-supported: pilaster, sign, reveals; unsupported/generic: transom_sill); triangles 1826->1844, bbox [93.3, 17.2, 90.3]->[102.4, 17.2, 94.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
