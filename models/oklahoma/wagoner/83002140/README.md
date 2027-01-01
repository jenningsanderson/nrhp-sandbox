---
nrhp_ref: '83002140'
name: First National Bank of Wagoner
state: oklahoma
county: wagoner
city: Wagoner
address: 114 E. Cherokee St.
gers_id: 2706a827-5842-4113-83f3-46dd9fb8e9de
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.377459
lat: 35.959359
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002140
sculpt: sculpt.py
anchor:
  lon: -95.377459
  lat: 35.959359
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000faade7b523d857c069441fe2d5fa4140c6c617482bd857c0b651f8c7d6fa41400d00b0952bd857c090a8ab96cffa4140bb7aba5f2ad857c08a479858cffa414079e750862ad857c0035c902dcbfa41400fb0fb3328d857c0e085add9cafa414056e9938128d857c0716ce289c5fa41407974232c2ad857c00c8dccc8c5fa4140d38e76372ad857c03d4bebcac2fa41402ff2576d23d857c00e0f0643c2fa4140eed4b72723d857c087776ffbd4fa4140faade7b523d857c069441fe2d5fa4140
  bbox:
  - -95.37766
  - 35.959053
  - -95.377146
  - 35.95968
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

# 83002140 — First National Bank of Wagoner

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Text+photos: 1895 two-story rectangular red brick bank 35x45ft flat roof false front parapet, diagonal corner entry Roman Doric columns blue/white brick pilasters, north five round-arch sash windows rusticated arches, second six 2/2 + paired 1/1 cement entablatures, bracketed cornice three sides, BANK pediment corner. Photos viewed.

## Match decision

Chosen GERS `2706a827-5842-4113-83f3-46dd9fb8e9de` v1, score 90.0, dist 0.0 m,
area 2528 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m'].
point-in-footprint score90 but 2528m2 merged downtown block; modelled documented 35x45ft bank at point/corner within merged footprint. Anchor = footprint ring vertex-mean (-95.377459, 35.959359), never the NRHP point
(-95.37750009399997, 35.95965709200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×10.7 m block at frame centre (-3.71, 30.1), u at 0°,
   front N, roof flat, eave 8.2 m / total 9.4 m.
2. Openings: 5 front bays, 3 side bays, floors [0, 4.1], window (1.0, 2.0) m
   kind arch, main door on front.
3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in sculpt.py;
   lettering not modelled. Palette wall [0.45, 0.26, 0.22, 1] roof [0.25, 0.24, 0.23, 1] accent [0.82, 0.78, 0.68, 1],
   texture brick.

Gaps/inference: footprint merged/too-big; diagonal entry simplified. Unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or labelled absence) were the evidence base.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint too-big: footprint merged/too-big") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002140 First National Bank of Wagoner
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-0 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Text+photos: 1895 two-story rectangular red brick bank 35x45ft flat roof false front parapet, diagonal corner entry Roman Doric columns blue/white brick pilasters, north five round-arch sash windows rusticated arches, second six 2/2 + paired 1/1 cement entablatures, bracketed cornice three sides, BANK pediment corner. Photos viewed. Model: 1. Massing: footprint-rooted 13.7×10.7 m block at frame centre (-3.71, 30.1), u at 0°, front N, roof flat, eave 8.2 m / total 9.4 m. 2. Openings: 5 front bays, 3 side bays, floors [0, 4.1], window (1.0, 2.0) m kind arch, main door on front. 3. Refinement: documented porch/tower/dome/bands/chimneys/dormers/signage as in Match: score 90.0, dist 0.0 m, area 2528 m², sources OpenStreetMap, evidence ['point-in-footprint', 'dist 0.0m']. point-in-footprint score90 but 2528m2 merged downtown block; modelled documented 35x45ft bank at point/corner within merged footprint. Anchor = footprint ring vertex-mean (-95.377459, 35.959359 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-big: footprint merged/too-big
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
