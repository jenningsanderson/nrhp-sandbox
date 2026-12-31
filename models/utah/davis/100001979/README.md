---
nrhp_ref: 100001979
name: Layton Oregon Short Line Railroad Station
state: utah
county: davis
city: Layton
address: 200 S Main St.
gers_id: 48aa4a60-0391-4afe-9295-ddf9c791464f
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.9646185
lat: 41.056836950000005
eave_height_m: 3.7
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001979
anchor:
  lon: -111.9646185
  lat: 41.056836950000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002aff5a5eb9fd5bc05a475513448744409f7f715fbdfd5bc0097888354b874440c24f1c40bffd5bc0f92c74ca488744404dcf053fbbfd5bc04afc40a8418744402aff5a5eb9fd5bc05a47551344874440
  bbox:
  - -111.964798
  - 41.0566912
  - -111.964439
  - 41.0569827
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 31adfa8f-c132-4d81-9a58-ed98a0ec272c
  judge_agent: fb172355-c827-4cf7-ab06-a181d6cbcfd3
  fix_agent: 92783325-ca94-46b2-8d4f-9749f6fef043
  rejudge_agent: c8449919-e045-49ff-9c35-22eb091f4b96
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001979 — Layton Oregon Short Line Railroad Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1912 2-story frame combination depot/freight, Prairie School wide eaves, footprint ~31x88 ft, thirds: freight/waiting ends, center ticket office in projecting square bay, 2nd-floor stationmaster quarters as large pyramid-roof dormer over center third, hipped roofs over 1-story ends, 5 ft overhanging eaves with paired brackets, belcast eaves, finials, drop-novelty siding over vertical T&G base, tan with dark brown base/trim, 6/9-over-1 windows, chimneys removed 1972. Historic + 2012 photos in Text PDF viewed. Frame rotated 130 deg along long axis.

## Match decision

Top candidate score 38.8, 1.2 m, 399 m2 diagonal trace; documented 9.4x26.8 m plan modelled within trace along its long axis; accepted. Chosen GERS 48aa4a60-0391-4afe-9295-ddf9c791464f, score 38.8, dist 1.2 m,
area 398.9 m2, sources ['OpenStreetMap'], name Cafe Sabor.
Anchor = footprint ring vertex-mean (-111.9646185, 41.056836950000005), never the NRHP
point [-111.96457999999996, 41.05690500000003]. Duplicate-GERS check within tranche UT-11: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers/dormers/chimneys per
   Section 7 and photos, dense regular rhythm, signature features full scale.
3. Materials/refinement: clapboard wall texture with wall baseColorFactor,
   dark-glass accent, trim bands/brackets/rails/steps as documented.

Heights: eave 3.7 m, total 8.8 m. Eave 3.7 m, center pyramid 8.8 m from documented thirds/photo.
Gaps/inference are labelled in Evidence and the sculpt.py docstring; unseen
elevations follow the documented bay rhythm.
No Mapillary used (NPS/SHPO text+photos sufficient, or none available - see Evidence).

## Materials used

- Nomination Text PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001979.pdf
- Nomination Photos PDF: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001979.pdf
- NRHP asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001979


- Overture 2026-12-16.0 footprint 48aa4a60-0391-4afe-9295-ddf9c791464f (embedded FOOTPRINTS + WKB in sculpt.py)

## Stage 5 fix (UT-11 judge round)

opened blank ticket-office bay with door + flanking windows, steepened center pyramid roof, grounded finial with base, dark accent base band, denser paired eave brackets.
Regression pass: regular windows, no floating features, flat roofs flat, porches open, no new overlaps intended. Candidate copied to `rounds/stage-5.gltf`; rendered and visually checked. JUDGE.md/index untouched; FOOTPRINTS unchanged.

## Judge reviews

# Judge — 100001979 Layton Oregon Short Line Railroad Station

Independent judge (did not sculpt this model), UT-11 Davis County. Rendered candidate.gltf at four azimuths (35/125/215/305, covering west/north facades) and compared with nomination/SHPO photos and Section 7 evidence in cache-ut11 and README. Texture is present in glTF; flat-color render checked against sculpt.py palette. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Identity-held refs stay HELD unless cache proves identity/form.

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Center ticket-office bay is a blank solid and center pyramid roof reads as low hip; finial is a thin spike and dark-brown base band is weak.
footprintProblem: none
Fix instructions: Open ticket bay with windows/door, steepen center pyramid dormer roof, add paired eave brackets and dark base/trim contrast.
Regression check: Windows regular thirds rhythm; finial spike floats visually; roofs hipped not flat; silhouette center too low; bay solid (fix above).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix these models), UT-11 Davis. Rendered rounds/stage-5.gltf at az35/125/215/305 plus stage-3 az35 for regression, checked material palette, and compared with cache-ut11 photos/Section 7 evidence and README/JUDGE.md. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: center pyramid roof still reads somewhat low/hip-like and end walls are blank tan.
footprintProblem: none
Regression check: ticket bay opened with door/windows, finial grounded, dark base band present, thirds rhythm regular, no floating features.
Justification: Long thirds massing, projecting ticket bay, hipped ends, brackets and tan/dark-brown palette now match Section 7 well enough to pass.
