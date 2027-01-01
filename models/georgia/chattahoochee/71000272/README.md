---
nrhp_ref: '71000272'
name: Riverside
state: georgia
county: chattahoochee
city: Fort Benning
address: 100 Vibbert Ave.
gers_id: ee083de4-8354-4aba-abf3-7acf48d8b2bb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.95930063
lat: 32.36713909
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000272
sculpt: sculpt.py
anchor:
  lon: -84.95930063
  lat: 32.36713909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000002486de2643d55c08b37328ffc2e4040b54e01d5643d55c0c7b13f9afb2e40406f9406c8613d55c03eb48f15fc2e4040da30540f623d55c029ef3e22012f4040fd8dd195633d55c0238e2be4002f4040a9a67fa4633d55c0464a69ec012f4040de9c0079653d55c088afc0a1012f4040a8e56267653d55c0414bb269002f4040a27e17b6663d55c0a125d934002f4040a86cfd99663d55c04ea37f38fe2e4040adb0cf52683d55c00d86dff2fd2e40405a84622b683d55c08b6b7c26fb2e4040d8971183653d55c0f635dc91fb2e404091d1a68f653d55c0f0445a74fc2e404002486de2643d55c08b37328ffc2e4040
  bbox:
  - -84.9594924
  - 32.3670395
  - -84.9590931
  - 32.3672462
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8fa42212-29d3-46ac-97c3-1d34dafa0a16
  judge_agent: 378a1bf2-2a64-4333-8c3f-c5490d86ba0e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000272 — Riverside

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf`
(= candidate, judge fix round). Status held: awaiting re-judge.

5. Judge j-ga2 3/3/3/4/3=3.2 HELD (porch thin slabs/stilts, no railings). Stage-5 fix: thick porch floors/decks, sturdy gallery columns (r0.27/0.23), lower+upper front and side railings, enlarged central portico/balcony with rails, front shutters, chimneys capped at 10.2m total. Correction: porch extends beyond main-wall footprint as in photo (earlier 'inside footprint edge' claim withdrawn). Awaiting re-judge.

## Evidence

Riverside / Quarters No.1 Fort Benning: moved meeting-house nucleus with c.1910-19 additions, large porch all the way around, 2 kitchens, upstairs bedrooms, 3 chimneys (living room, dining room, between kitchens). Photo 1 viewed: two-story white house, full-width two-story porch with slender columns, central one-story portico with balcony above, broad hipped/gabled roof behind porch roof, dark shutters/openings, symmetrical bays.

## Match decision

Chosen ee083de4 score 90.0 point-in-footprint, dist 0.0m, area 571.7m2, height 6.18m, margin 61.5. Irregular outline modelled as main block + north bump; porch extends beyond main-wall footprint per photo (stage-5 correction).
Anchor = footprint ring vertex-mean (-84.95930063, 32.36713909), never the NRHP
point (-84.95928164799994, 32.36716446300005).

## Model / stages / palette / heights

1. Massing rooted in the footprint outline/sub-blocks per evidence.
2. Openings/features: bay rhythm, doors, windows per Section 7/photos.
3. Refinement: bands, porch/towers/chimneys/signage bands as documented;
   lettering not modelled.
Heights eave 7.4 m / total 10.2 m. Palette wall
[0.9, 0.88, 0.82, 1], roof [0.42, 0.4, 0.38, 1], accent [0.22, 0.3, 0.26, 1], texture
wood. Gaps/inference: Photo is distant/treed; bay count, shutter colour, roof pitch inferred; rear additions simplified; identity confident.
Mapillary not used.

## Judge reviews

# Judge — 71000272 Riverside (independent judge j-ga2)

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: The two-story wraparound porch — the building's identity in the photo — is thin slab decks on spindly stilts with no railings, extending beyond the footprint, instead of the photo's substantial gallery columns and central balcony portico.
footprintProblem: none

Evidence: Nomination text (moved meeting-house nucleus, c.1910-19 additions, large porch all the way around, two kitchens, upstairs bedrooms, three chimneys) and Photo 1 viewed (south-easterly view: two-story white house, full-width two-story porch with sturdy columns, central one-story portico with balcony above, broad roof behind porch roof, dark openings/shutters, symmetrical bays); Photo 2 is the caption form only. Render viewed (cache-ga2/judge-j-ga2/render-71000272.png).

Critique: Massing/roof 3 — two-story block, north addition bump and wraparound porch are present, but the main hip reads as a flat slab and porch decks are too thin/high; total height 10.2 m vs Overture 6.18 m is not reconciled. Openings/bays 3 — symmetrical regular bays and central doors on both floors; shutters/dark surrounds from the photo are only hinted by accent colour on some windows. Features 3 — central portico/balcony and three chimneys are present, but the portico is small/low, balcony railing is absent, and chimneys rise to 11.0 m, above the stated total height. Materials/color 4 — white wood walls, darker roof and dark-green accent match the photo/text well; shutter colour is inferred. Footprint fit 3 — point-in-footprint match is confident (score 90.0, 571.7 m2), but porch decks/columns extend well beyond the main walls on three sides, contradicting the README claim that the porch sits inside the footprint edge.

Regression/detail check: Bays remain regular; no invented dormers/signage. Silhouette detail fails on porch column weight/railing and chimney height, not on missing chimneys. Fix round: thicken/shorten porch columns, add gallery/balcony railings and a proper portico, contain or explicitly justify porch extent vs footprint, and cap chimneys within total height.

## Re-judge — rj-ga2 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/3/4/4/3 = 3.4
Verdict: HELD
Largest discrepancy: The gallery is now substantial, but the front elevation is asymmetric in the render — left-hand bays behind the porch are blank while right-hand shuttered bays read — against the photo's symmetrical bays, and the broad hip roof still reads as a flat slab.
footprintProblem: none

Evidence: Re-read nomination text in cache-ga2 (moved meeting-house nucleus, c.1910-19 additions, large porch all the way around, two kitchens, upstairs bedrooms, three chimneys) and viewed Photo 1 (two-story white house, full-width two-story porch, central one-story portico with balcony above, broad roof, dark openings/shutters, symmetrical bays). Fresh render cache-ga2/rj-ga2/render-71000272.png viewed; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — two-story block, north bump and wraparound porch present; main hip is slab-like and total height 10.2 m remains unreconciled with Overture height 6.18 m. Openings/bays 3 — bays/doors are coded symmetrically, but left front windows/shutters do not render, breaking the photo symmetry. Features 4 — thick decks, sturdy columns, lower/upper and balcony railings, enlarged central portico, shutters and three chimneys capped at total height all now present. Materials/color 4 — white wood, darker roof and dark-green accent match photo/text; shutter colour inferred. Footprint fit 3 — point-in-footprint match is confident; porch/portico extend beyond main-wall footprint as in the photo and that departure is now honestly recorded.
Regression/detail check: Bays remain regular where visible, no invented dormers/signage, chimneys no longer exceed total height. Detail failure is blank left bays and roof-slab silhouette. Next fix: make all front bays/shutters render symmetrically and give the main roof a photo-like pitch/eave behind the porch roof; reconcile height.
