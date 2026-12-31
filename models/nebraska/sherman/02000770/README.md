---
nrhp_ref: '02000770'
name: Frederick Hotel
state: nebraska
county: sherman
city: Loup City
address: 810 O St.
gers_id: b63df942-3795-4c8a-8a76-234ce80180ad
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged 1985.5m2 footprint vs 50x80ft hotel; inferred SE sub-rectangle
lon: -98.96920815
lat: 41.27510713
eave_height_m: 7.7
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000770.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000770.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000770
sculpt: sculpt.py
anchor:
  lon: -98.96920815
  lat: 41.27510713
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006ab05f660ebe58c0ac9223f83aa3444022d3eb600ebe58c06aae89bb30a34440a0c0e03f02be58c0e126a3ca30a34440887e124402be58c08adc1d6338a34440445266de05be58c0a21eec5e38a344406ed113e005be58c03b4d0b033ba344406ab05f660ebe58c0ac9223f83aa34440
  bbox:
  - -98.9696289
  - 41.2749247
  - -98.9688873
  - 41.2752384
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged 1985.5m2 footprint vs 50x80ft hotel; inferred SE sub-rectangle
  sculptor_agent: 27192706-1b02-41a3-a18a-6f9c2ca7877e
  judge_agent: cefcbb11-543d-42ab-805c-49ebe6b5e895
  fix_agent: 0b4f4b25-e00c-497c-b5cb-3bb6a39f01a5
  rejudge_agent: ed1158d5-9a73-441e-9d2c-7a9ad7d39432
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000770 — Frederick Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD 3.0 at stage 3 (footprint too-big/merged, unchanged); stage-5 fix awaiting re-judge.

## Evidence

1913 Commercial-style two-story red brick hotel, 50x80ft, SE corner of 8th and O; stone belt course between floors and below cornice; six 1/1 double-hung windows retained on primary east facade second floor, 2/2 windows on secondary north facade, first-floor windows replaced in original masonry openings; two entrances with extended brick porches (later glass-enclosed sides) separated by basement stair; sign 'THE FREDERICK' over east entrance. Photos 1-3 viewed (main, side, rear).

## Match decision

Chosen GERS `b63df942-3795-4c8a-8a76-234ce80180ad` v4, score 90.0, dist 0.0 m,
area 1985.5 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint but chosen GERS footprint is a merged 1985.5m2 L-shaped block (62x34.7m), far larger than documented 50x80ft (372m2) hotel - footprintProblem too-big/merged. Hotel modeled as the SE-corner 24.4x15.2m sub-rectangle of that footprint (east primary + north secondary facades, NRHP point inside it); rest of merged footprint is not the hotel and is not modeled. Identity of sub-rectangle inferred from corner/dimensions/facades, identity_held.
Anchor = footprint ring vertex-mean (-98.96920815, 41.27510713), never the NRHP point
(-98.96908202699996, 41.27497787100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.0°,
   model rect u 2.4..26.8, v -20.0..-4.8 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

5. Fix round (stage 5, judge largest discrepancy): removed centered door overlapping
   a first-floor window; paired doors now at the two porches (v=-17.6,-7.2), first-floor
   east windows only between porches. Porches rebuilt as extended brick porches: brick
   roof slab/base/knee walls/outer piers, glass-enclosed sides (accent), open entry,
   steps at each; basement stairwell with rails between porches. Merged-footprint
   sub-rectangle identity remains inferred/held — not fixable in sculpt.
   Regression check: upper bay rhythm unchanged, no invented dormers/chimneys.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.35, 0.34, 0.33, 1], accent [0.2, 0.22, 0.25, 1], texture brick.
Heights eave 7.7 m / total 8.2 m. Eave 7.7m/total 8.2m parapet from two-story form/photo; Overture height 4.27m is merged-footprint value, rejected.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 02000770 Frederick Hotel

Scores: 3.5/3/2.5/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: The footprint is a merged 1,985.5 m2 block and the hotel is an inferred 24.4x15.2 m sub-rectangle within it; within that, the two brick/glass-enclosed entrance porches are reduced to thin slabs on columns with a single centered door overlapping a first-floor window.
footprintProblem: too-big

Independent judge (did not sculpt). Evidence: nomination Section 7 and Photos 1-3 in cache-ne1-2; render of candidate.gltf.

Critique: Massing/roof 3.5 — two-story flat/parapet Commercial block at documented 50x80 ft dimensions, but rooted only in an inferred part of the merged footprint. Openings/bays 3 — six second-floor east windows and regular north rhythm are present, yet a centered east door coincides with a first-floor window and south/west bays are invented by repetition. Features 2.5 — stone belt courses and sign slab are present (lettering not modeled, acceptable), but extended brick porches with glass-enclosed sides, the paired entrances and basement stair between them are not convincingly modeled. Materials/color 3.5 — red brick palette/texture with pale stone bands fits; porch brick/glass contrast is missing. Footprint fit 2 — point-in-footprint score is high only because the GERS polygon merges the hotel with neighbouring mass; sub-rectangle identity is inferred from corner/dimensions/facades.

Regression/detail check: Upper windows are regular; no dormers/chimneys/statue invented. Silhouette is correct as a parapet block, but porch detail regresses to generic canopy slabs. Fix needs doors at the two porches, removal of the overlapping window, and brick/glass porch enclosures.

## Re-judge (stage 5, independent, did not sculpt/fix)

Final scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: The footprint is still a merged 1,985.5 m2 block and the hotel remains an inferred 24.4x15.2 m sub-rectangle within it; the porch/door fix does not resolve footprint identity.
footprintProblem: too-big

Evidence: nomination Section 7 and Photos 1-3 in cache-ne1-2; renders of rounds/stage-3.gltf vs candidate.gltf (= stage-5, hash-verified). Critique: Massing/roof 3.5 — two-story flat/parapet Commercial block at documented 50x80 ft, rooted only in an inferred part of the merged footprint. Openings/bays 3.5 — six second-floor east windows and regular north rhythm retained, centered door/window overlap removed, first-floor east windows now only between the porches; south/west bays still invented by repetition. Features 3.5 — paired entrances now sit at the two extended brick porches with glass-enclosed sides, open entries, steps, and the basement stairwell with rails between them, matching text/photos; sign slab present, lettering not modelled (acceptable). Materials/color 3.5 — red brick palette/texture, pale stone belt courses and dark glass porch sides fit; porch brickwork reads plain in render. Footprint fit 2 — unchanged: point-in-footprint score is high only because the GERS polygon merges the hotel with neighbouring mass.

Regression/detail check vs stage 3: No regression — upper bay rhythm unchanged and regular, generic canopy slabs replaced by documented brick/glass porches, no dormers/chimneys/statue invented, signage slab retained without fake lettering. Held solely on footprint fit (2 < 3) and mean below bar.
