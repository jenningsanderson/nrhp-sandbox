---
nrhp_ref: '95000180'
name: Opera House--Starnes Jewelers Building
state: north-carolina
county: stanly
city: Albemarle
address: 127--133 W. Main St.
gers_id: 75438c92-464a-4022-a0e9-540d453bf9d0
overture_version: 1
status: held
held_reason: 'identity held: south-side reassignment, nearest rejected'
lon: -80.19880197
lat: 35.35009675
eave_height_m: 9.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000180
  substitute_evidence: https://files.nc.gov/ncdcr/nr/ST0667.pdf
sculpt: sculpt.py
anchor:
  lon: -80.19880197
  lat: 35.35009675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a826778eb70c54c0828c2551d4ac41403590d37cba0c54c0cf85915ed4ac414035ecf7c4ba0c54c06e26f098cbac4140435e6adfb70c54c06e26f098cbac4140a826778eb70c54c0828c2551d4ac4140
  bbox:
  - -80.1988995
  - 35.3499633
  - -80.1987034
  - 35.350231
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: south-side reassignment, nearest rejected'
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: 2aa873d4-d181-4d50-8e59-d6653f62d4ce F3
  rejudge_agent: 952da55d-1dbf-4f6c-9efd-e81fda5cf3af RJ3 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95000180 — Opera House--Starnes Jewelers Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: judge stage-4 scores 3.5/3/3.5/4/3 = 3.40, HELD (see JUDGE.md); stage-5 fix below, awaiting re-judge.

## Evidence

1907-08 two-story-with-attic (2.5-story) Colonial Revival brick commercial building, parapet-front standing-seam metal roof, pair of storefronts flanking center stair doorway, opera house/offices above; 1939 Art Moderne black Carrara glass storefronts with plate glass/chromium; round pivot windows with spider-web muntins noted in district nomination. NPS PDFs not digitized; NC HPO nomination extracts read, no photo viewed.
Substitute evidence cited: https://files.nc.gov/ncdcr/nr/ST0667.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `75438c92-464a-4022-a0e9-540d453bf9d0` v1, score 23.3, dist 16.7 m,
area 478.5 m², sources OpenStreetMap.
Rejected nearest north-side footprint (7.5m, 533m2): nomination/district text places building on SOUTH side of W Main St. Chosen south-side 478.5m2, 16.7m, score 23.3, size fits two storefronts + deep hall; smaller 244m2 south-west neighbour rejected as too narrow for 127-133 frontage.
Anchor = footprint ring vertex-mean (-80.19880197, 35.35009675), never the NRHP point [-80.19880474599995, 35.35038070200005].
Identity: identity held: south-side reassignment, nearest rejected.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-8.2, 8.2, -14.8, 14.8, 9.4, 'flat', 10.6)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.
5. Fix round (stage-5, addressing the judge's largest discrepancy): parapet-front attic story (brick parapet + returns, standing-seam shed roof set back behind it, attic openings, coping) replacing the flat 1.2 m slab; duplicated ground storefront windows behind the Carrara band removed (glazing + centre stair door on the Carrara front plane only, chromium framing added); invented black sign band removed.

Palette wall [0.58, 0.35, 0.28, 1], roof [0.5, 0.52, 0.54, 1], accent [0.08, 0.08, 0.09, 1], texture brick.
Heights eave 9.4 m / total 10.6 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 95000180 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Identity is a reasoned rejection of the nearest footprint (south-side-of-W-Main argument, 16.7 m, score 23.3) with no photo viewed, and the parapet-front standing-seam roof/attic story is a flat 1.2 m slab with no attic expression.
footprintProblem: unsure-match

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Best footprint fit in tranche (485 m2 rect vs 478.5 m2) and black Carrara storefront + centre stair door + arched upper windows capture the documented 1907/1939 layers, but ground windows are duplicated behind the Carrara band (openings at both v=14.8 and v=15.2), the round pivot/spider-web windows become 4 arches + 1 disc, a black sign band is invented, and side/rear elevations are upper-only token windows.

## Regression / detail check
Regular bay rhythm, no window-shape regression; duplicate storefront openings are a layering defect to remove. Verify identity and upper-facade design from NC HPO ST0667 photos — nearest to pass after the school.

## Re-judge RJ3 (stage-5, independent — not the sculptor/fixer)
Final scores: 4/3.5/3.5/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains a reasoned south-side reassignment (nearest rejected, no photo viewed) and the round pivot/spider-web upper windows are approximated as four arches plus a centre disc, with three inferred attic openings in the parapet.
footprintProblem: unsure-match
Critique: Stage-5 fix verified in sculpt.py and render: brick parapet with returns/coping and set-back standing-seam shed roof replace the flat slab, duplicated ground windows behind the Carrara band and the invented sign band are gone, glazing/centre stair door sit on the Carrara plane with chromium framing. Rect 485 m2 vs 478.5 m2 footprint is the tranche's best fit; footprint score capped at 3 by identity uncertainty, not shape. Side/rear elevations remain upper-only token windows.
Regression/detail check: No regression vs stage-3; bay rhythm regular, no overlapping/irregular windows, no invented signage/chimneys/dormers. Attic openings are labelled inference in code. Pass bar met (mean>=3.5, none<3, footprint=3).
