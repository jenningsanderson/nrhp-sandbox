---
nrhp_ref: '82002938'
name: Montevideo Carnegie Library
state: minnesota
county: chippewa
city: Montevideo
address: 125 N. 3rd St.
gers_id: 5f5de005-cc19-4fba-a84d-a528b184a71c
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: footprint too-big ~2x documented; address alignment
  choice'
lon: -95.723429
lat: 44.946479
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002938
sculpt: sculpt.py
anchor:
  lon: -95.723429
  lat: 44.946479
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000091f3fe3f4eee57c01bbad91f2879464091f3fe3f4eee57c0b29fc552247946409e094d124bee57c0b29fc552247946409e094d124bee57c01bbad91f2879464091f3fe3f4eee57c01bbad91f28794640
  bbox:
  - -95.723526
  - 44.946421
  - -95.723332
  - 44.946537
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: footprint too-big ~2x documented; address
    alignment choice'
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002938 — Montevideo Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1906 Montevideo Carnegie Library: essentially square 30x32 ft frame structure with pressed-brick veneer and Bedford stone trim, one story on high basement, low hipped asphalt-shingle roof, central entry in pedimented portico with paired Ionic columns on high brick plinths, garland-and-swag tympanum with dentils, double door with brick quoins and semicircular arch, brick quoins at all corners, symmetrical Neo-Classical east facade. Section 7 read; Photos PDF viewed (east facade).

## Match decision

Chosen GERS `5f5de005-cc19-4fba-a84d-a528b184a71c` v3, score 17.6, dist 22.4 m,
area 197.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Assumptive match: candidate 1, dist 22.4 m west of NRHP point on N 3rd St, score 17.6, area 197.4 m2. Address alignment (125 N 3rd, between Budd 219 to the north and lower numbers south) favours this middle footprint over the smaller northern candidate (107 m2, closer to documented 30x32 ft) and L-shaped southern candidate; footprint is about twice documented area, likely including later addition/merged rear volume. Identity_held and footprint-too-big flagged.
Anchor = footprint ring vertex-mean (-95.723429, 44.946479), never the NRHP point
(-95.72304813199997, 44.94648397900005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8×15.2 m frame (u at -90°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 5.6 m / total 8.0 m. Eave 5.6 m over high basement / low hip total 8.0 m from photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 82002938 Montevideo Carnegie Library

Scores: 2.5/3.5/3.5/4/2 = 3.10
Verdict: HELD
Largest discrepancy: chosen footprint (197.4 m2) is about twice the documented 30x32 ft (~89 m2) plan, stretching the essentially square library into a long rectangle under an over-dominant hip roof
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Pedimented portico with paired Ionic columns on plinths, symmetrical east front with large windows, high-basement windows, corner quoins, Bedford stone water table, steps and pressed-brick walls match Section 7/photo in elevation, but plan/roof proportions are wrong and identity is assumptive — a smaller northern candidate was closer to documented size. Regression/detail: stage-3 = candidate; front symmetry regular, garland tympanum/dentils only token, no invented chimney/dormers.
