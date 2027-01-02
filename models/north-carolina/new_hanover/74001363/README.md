---
nrhp_ref: '74001363'
name: Federal Building and Courthouse
state: north-carolina
county: new_hanover
city: Wilmington
address: N. Water between Market and Princess St.
gers_id: 1654c68c-c68b-4e02-8b98-74251c2dd868
overture_version: 2
status: finished
held_reason: null
lon: -77.94967165454545
lat: 34.2357838
eave_height_m: 16.0
total_height_m: 17.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001363
  substitute_source: http://livingplaces.com/NC/New_Hanover_County/Wilmington_City/Federal_Building_and_Courthouse.html
sculpt: sculpt.py
anchor:
  lon: -77.94967165454545
  lat: 34.2357838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000007db83f72c67c53c05726fc523f1e41408c53083fcc7c53c08d9b1a683e1e4140621c12adcb7c53c00127254e381e414040529f3fc87c53c0b31314f5381e41405924dc1ac77c53c01559c6e1271e4140e0714001ca7c53c0f859c05f271e4140b73a4a6fc97c53c00daf7f32211e4140e91be269c37c53c048ad8b36221e414019fca2a9c37c53c0405475ea251e414084aff902c47c53c0f0ec3c3b2a1e41405f01f15fc57c53c07f4b00fe291e41407db83f72c67c53c05726fc523f1e4140
  bbox:
  - -77.9499662
  - 34.2353881
  - -77.9494271
  - 34.2363075
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8c962bbc-4428-466e-94c7-b24c8625f7f5 S5
  judge_agent: 8852b1a1-a136-4222-8e6b-2f0130fe5da2 J5 independent (did not sculpt)
  fix_agent: cbe3c195-d8e2-49ac-89f8-336634efa8ba F4
  rejudge_agent: 5f984d42-1e68-470d-830c-0070d81bf465 RJ4 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74001363 — Federal Building and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS PDFs not-digitized placeholders. Nomination-derived extract (LivingPlaces): 1916-19 three-story Classical Revival light-sandstone building, 332x113 ft, central mass with balanced projecting wings with engaged pedimented porticos, rusticated first floor, stringcourse, columns/pilasters upper floors, frieze+cornice+solid balustrade, 15 openings across central mass and 5 on projecting ends, 8/8 windows, French doors with cast-iron balustrades on second floor; south facade 8 openings, north 7. Courtyard behind not modelled in detail.

NPS Text and Photos PDFs were fetched cache-first and are not-digitized
placeholders for this record; no NPS photos were viewed and none are claimed.
Mapillary was not used.

## Match decision

Chosen candidate 0: score 104.3 point-in-footprint, dist 0.0 m, area 2084.4 m2, name 'Alnton Lennon Federal Courthouse'; margin 95.2. Footprint length 99.9 m matches documented 332 ft (101.2 m); depth extent includes projecting wings.
Anchor = footprint ring vertex-mean (-77.94967165454545, 34.2357838), never the NRHP point
(-77.94971785799999, 34.235439384000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 99.9x41.5 m form on footprint axes
   (u at 94.8 degrees), roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, porch/portico/belfry/steps and other documented
   features as specified in `sculpt.py`; lettering/signage not modelled.
5. Fix round (stage 5): Massing now tiles the footprint extent (u -42.6..57.2, v -19.1..22.4: recessed central mass, projecting wings, rear south block) and stringcourse/cornice/rustication bands follow each mass instead of floating across the recess; central entrance with steps added, second-floor French doors with cast-iron balustrades, engaged pilasters, and wing porticos given entablatures/pediments with columns against the wing fronts. Judge stage-3 largest discrepancy addressed; awaiting re-judge.

Heights eave 16.0 m / total 17.4 m. Palette wall [0.82, 0.78, 0.68, 1],
roof [0.45, 0.45, 0.47, 1], accent [0.35, 0.38, 0.42, 1], texture stone.
Gaps/inference are flagged in the evidence and match sections; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 74001363 (NC tranche-3, independent judge J5)

Scores: 3.5/3.0/2.5/4.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Full-rectangle stringcourse/cornice/rustication bands float across the recessed central front, and there is no entrance at all
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Evidence: NPS Text/Photos PDFs in sculptor cache-t3-s5 are 22,151-byte
not-digitized placeholders for this record; judged against the substitute
extract and match evidence in README.md plus inspection of sculpt.py /
candidate.gltf dimensions. No NPS photos were viewed.

## Critique

Length, central mass with projecting wings, 15 central + 5 wing openings, 8 south/7 north end openings, engaged wing porticos with pediments and light sandstone all track the extract. However all three floors get identical windows (no French doors, cast-iron balustrades, pilasters/columns or rustication relief), ground floor has no door, portico columns stand beyond the footprint with no entablature, and the perimeter bands span the full 102x34.5 m rectangle across the recess. Model length/depth and +7 m centre offset do not match the 99.9x41.5 m footprint extent (courtyard/U depth unmodelled), despite the point-in-footprint match.

## Regression / detail check

Windows very regular and count-accurate but monotonously identical by floor. Silhouette: wing pediments present; floating bands and missing entrance are the detail failures, not added ornament.

## Re-judge — stage 5 (NC tranche-3, independent re-judge RJ4)

Final scores: 4.0/3.5/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Wing portico pediments are flat front triangles rising above the main cornice, rear and inner-wing openings are invented, and the courtyard/U depth is simplified into solid rectangular masses
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Evidence: README substitute nomination-derived extract (NPS PDFs not-digitized placeholders, no NPS photos viewed), sculpt.py inspection and candidate.gltf bounds (render of this large candidate timed out and was not viewed). Stage-5 fixes verified in code: massing tiles the footprint extent (recessed central mass, projecting wings, rear south block; summed mass area close to the 2,084 m2 footprint), rustication/stringcourse/frieze-cornice/balustrade bands follow each mass including inner wing faces instead of floating across the recess, central entrance with steps added, second-floor French doors with cast-iron balustrade rails, engaged pilasters between central bays, and wing porticos with columns, entablatures and pediments against the wing fronts. Opening counts track the extract (15 central, 5 per wing front, 8 south, 7 north); light sandstone palette well evidenced.

Regression / detail check: No regression versus stage 3 — floating full-rectangle bands and missing entrance fixed, added French doors/pilasters/portico detail is documented, windows stay regular and count-accurate with floor-to-floor variation now present. Silhouette: wing pediments and solid balustrade read; no statue/spire confusion.
