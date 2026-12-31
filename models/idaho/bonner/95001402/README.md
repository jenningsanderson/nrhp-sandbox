---
nrhp_ref: '95001402'
name: Priest River High School
state: idaho
county: bonner
city: Priest River
address: 1020 W. Albeni Hwy.
gers_id: 98566d52-b733-4b9c-a4f3-352763415fe6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.91874292173912
lat: 48.1810746
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001402
sculpt: sculpt.py
anchor:
  lon: -116.91874292173912
  lat: 48.1810746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000669fc728cf3a5dc0811832683217484092f1de07d63a5dc0ce119e753217484039ee940ed63a5dc072d98de32c174840f9d62c3cd43a5dc08a1b5cdf2c1748402256da3dd43a5dc0c0aa1f402b174840b715b13ed43a5dc00e901e752a1748405e15037fd33a5dc0e41071732a174840f3d4d97fd33a5dc0c7e358cd29174840b275ba3dd23a5dc008a5d4ca291748407dd5253ed23a5dc0b54a557f291748401d2098a3c73a5dc097d585692917484052c02ca3c73a5dc0a96e89b729174840ace0b721c63a5dc0eb2f05b529174840b8019f1fc63a5dc05b272ec72b174840068b790cc53a5dc031a880c52b174840a76b370bc53a5dc0b39a09e12c174840afc7e990c03a5dc04e5fcfd72c174840802c4487c03a5dc044f41032351748406f298cd2ca3a5dc06269e04735174840b60600d8ca3a5dc08efa35a3301748403f04b05cca3a5dc0f93a5fa230174840d4c3865dca3a5dc035e37ed12f174840ba9d222ccf3a5dc09a1eb9da2f174840669fc728cf3a5dc08118326832174840
  bbox:
  - -116.919315
  - 48.1809513
  - -116.918001
  - 48.1813135
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001402 — Priest River High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Art Moderne poured-concrete school: basement+first story with second story in center section only, set-back end wings (auditorium/gymnasium), horizontal grooves, long bands of multi-light metal windows, flat roofs with dark tile parapet capping, central recessed entry up long concrete stairs, three tall narrow entry windows with small square windows above and three round openings in outset parapet. Photos: view NW, entry detail, rear SE.

## Match decision

Nearest candidate 7.1m (score 32.9) area 2822m2, 97.5x40m complex outline; assumptive flag, merged wings/gym demoted behind main bar at documented scale. Rejected named businesses 280m+ away.
Confidence: medium-high (assumptive, scale/plan convergence). Candidate score 32.9, dist 7.1m,
area 2822.1m2, Overture height 5.5209879875183105.
Anchor = footprint ring vertex-mean (-116.91874292173912, 48.1810746), never the NRHP point
(-116.91843460699994, 48.18088714500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.85, 0.83, 0.78, 1], roof [0.35, 0.33, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture concrete.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

End wings returned to poured concrete (wall, baseColorFactor; dark-blue accent removed, accent now plain dark glass); central Art Moderne entry rebuilt as outset parapet pavilion with three tall narrow windows, small square windows above and three enlarged round parapet openings, Moderne fins, canopy on seated cyl columns (verified ground-to-canopy) and long stairs; long multi-light window bands and horizontal groove bands restored on front and wings, dark tile parapet capping. Openings offset from model centre, not merged-complex centroid.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Stage-6 fix (2026-12-30)

Re-rooted the massing in the footprint U-plan at full complex extent
(classroom bar across the south front, second story in the centre only,
auditorium/gym wings set back behind it) and replaced the shed roof planes
with true flat roofs: dark tile parapet capping band + flat roof slab.
Central Art Moderne entry enlarged and stacked to read at complex scale:
outset bay with Moderne fins, recessed double doors up long stairs under a
canopy on round piers seated ground-to-canopy, three tall narrow windows,
small square windows above, three enlarged round medallions in the outset
top panel. Long window bands restored as dark backing strip + tall
multi-light windows over a basement row, broken only by the entry bay;
deep horizontal groove bands at regular intervals (closer on the classroom
section); set-back wing fronts get tall windows and a wing entrance, while
filled side/rear openings stay plain (no invented grids). Poured concrete
throughout, dark glazing.
footprintProblem: one-of-several — assumptive merged complex outline
(2,822 m2) contains classroom bar, auditorium and gymnasium in one
footprint; wing/gym split within it is schematic.
`rounds/stage-6.gltf` = `candidate.gltf` (sculpt.py no-args, verified).
Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 95001402 Priest River High School

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2.5
- materials/color: 2.5
- footprint fit: 3
- mean: 2.7

## Verdict
FAIL

## Largest discrepancy
Central Art Moderne entry, three tall windows, round parapet openings, horizontal grooves and long window bands are lost/flattened; end wings render in dark-blue accent, not poured concrete.

## footprintProblem
true — Assumptive merged complex (2,822 m2): footprint capped at 3; wings/gym demotion is schematic.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3
- openings/bays: 3
- features: 3
- materials/color: 3.5
- footprint fit: 3
- mean: 3.1

## Verdict
FAIL

## Largest discrepancy
Dark-blue wings are gone (no regression) but at complex scale the central Art Moderne entry, three tall windows, round parapet openings and long window bands still barely read; massing is a flattened schematic of the merged complex.

## footprintProblem
true — Assumptive merged complex (2,822 m2): footprint capped at 3; wings/gym demotion is schematic.

Final scores: 3/3.5/3/3.5/3 = 3.2
Verdict: HELD
Largest discrepancy: U-plan, flat roofs and window bands improved vs stage-5, but at complex scale the Moderne entry remains low/small and its three medallions render as dark semicircles clipped by the parapet cap.
footprintProblem: one-of-several
