---
nrhp_ref: '83002110'
name: Henry, Hugh, House
state: oklahoma
county: okmulgee
city: Henryetta
address: N. 3rd St.
gers_id: ca6b7344-2b05-4da0-9792-6759ba95a723
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held assumptive nearest
lon: -95.98373331
lat: 35.45044221
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002110
sculpt: sculpt.py
anchor:
  lon: -95.98373331
  lat: 35.45044221
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000178f41ddf6fe57c0a9e1b611aab941409f9dc200f8fe57c086e3f90ca8b94140114b6f24f5fe57c03b866cc5a3b941403050ad19f4fe57c08ddab39da5b94140b8d4f7d0f4fe57c0ab9102b0a6b94140dd6bf761f3fe57c0d34cf73aa9b941405f2dd21ff5fe57c00740dcd5abb94140c922a875f6fe57c01a6f8676a9b94140178f41ddf6fe57c0a9e1b611aab94140
  bbox:
  - -95.9838869
  - 35.4503104
  - -95.9836049
  - 35.4505565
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
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held assumptive nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002110 — Henry, Hugh, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photos viewed. 1902 Hugh Henry House: 2-storey white clapboard 40x60ft T-plan with 15x40ft rear appendage, gabled roof, 2-storey facade porch 6 plain columns on sandstone pedestals + balustraded deck, 1-storey shed porches N/S/rear, 1/1 windows, interior brick chimney on ridge, sandstone foundation. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `ca6b7344-2b05-4da0-9792-6759ba95a723` v4, score 26.6, dist 13.4 m, area 336.6 m², sources ['Microsoft ML Buildings'].
nearest dist13.4m score26.6 area336.6 incl porches; assumptive nearest<=25m on N 3rd St, identity_held. Anchor = footprint ring vertex-mean (-95.98373331, 35.45044221), never the NRHP point [-95.98360716099995, 35.45064290500005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×18.3 m block on footprint PCA axes (u at -51.0°), gable_u roof, 2 storey(s).
2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: porch_tall, balcony, chimney1, steps; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 6.6 m / total 9.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held assumptive nearest") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002110 Henry, Hugh, House
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held assumptive nearest
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photos viewed. 1902 Hugh Henry House: 2-storey white clapboard 40x60ft T-plan with 15x40ft rear appendage, gabled roof, 2-storey facade porch 6 plain columns on sandstone pedestals + balustraded deck, 1-storey shed porches N/S/rear, 1/1 windows, interior brick chimney on ridge, sandstone foundation. Model: 1. Massing: footprint-rooted 18.4×18.3 m block on footprint PCA axes (u at -51.0°), gable_u roof, 2 storey(s). 2. Openings: 5 front bays, 4 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: porch_tall, balcony, chimney1, steps; wall/roof/accent palette from evidence; lettering not mod Match: score 26.6, dist 13.4 m, area 336.6 m², sources ['Microsoft ML Buildings']. nearest dist13.4m score26.6 area336.6 incl porches; assumptive nearest<=25m on N 3rd St, identity_held. Anchor = footprint ring vertex-mean (-95.98373331, 35.45044221), never the NRHP point [-95.98360716099995, 35.4506429050 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held assumptive nearest
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
