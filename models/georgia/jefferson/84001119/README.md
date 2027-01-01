---
nrhp_ref: '84001119'
name: Cunningham-Coleman House
state: georgia
county: jefferson
city: Wadley
address: SE of Wadley
gers_id: fd838b79-9282-4cb9-8f78-a0092b656d48
overture_version: 4
status: finished
held_reason: null
lon: -82.3454479
lat: 32.84583055
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001119
sculpt: sculpt.py
anchor:
  lon: -82.3454479
  lat: 32.84583055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000509610621d9654c09587e013466c40409e3358271d9654c01aa6b6d4416c404016e6f3401a9654c097adf545426c4040c948ac7b1a9654c0128f1f85466c4040509610621d9654c09587e013466c4040
  bbox:
  - -82.3455434
  - 32.845759
  - -82.3453524
  - 32.8459021
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001119 — Cunningham-Coleman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 4/4/4/3/4 = 3.80 PASS.

## Evidence

Raised weatherboarded Greek Revival Sand Hills cottage, two-over-four central-hall plan, balloon frame on 4-ft stuccoed brick piers, recessed full-front hexastyle Doric verandah reached by wide stair, boxed cornice, narrow blind frieze, trabeated entrance with sidelights/transom and Doric pilasters, six-over-six windows with louvered shutters, symmetrical interior chimneys, faces south. Photos 1-4 (exteriors) viewed: white siding, dark shutters/roof, porch railing, screened rear porch.

## Match decision

Chosen GERS `fd838b79-9282-4cb9-8f78-a0092b656d48` v4, score 37.4, dist 2.6 m,
area 239.1 m², sources Microsoft ML Buildings. score 37.4, dist 2.6 m, area 239.1 m2, sole candidate within range; 16.6x14.4 m rectangle at 5 deg fits house+full-front verandah footprint. Identity confidence: high.
Anchor = footprint ring vertex-mean (-82.34544790, 32.84583055), never the NRHP point
(-82.34548659599994, 32.845738856000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 5°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs/statue
   as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 4/4/4/3/4 = 3.80 PASS. Largest discrepancy: oversized near-black foundation piers; screened rear porch omitted.
5. Fix (stage-5, = candidate): piers slimmed 0.9->0.6 m and light stucco (trim); screened rear porch added (deck, screen panels, columns, shed roof, steps; extends beyond ML rectangle, flagged). Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 6.4 m / total 9.6 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.93, 0.92, 0.88, 1], ROOF [0.3, 0.3, 0.32, 1],
ACCENT [0.12, 0.14, 0.13, 1], texture wood. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama search returned no panoramas near this site and was not used — NPS
text/photos were the evidence (text-only where Photos PDF is a not-digitized
placeholder, noted above).

## Judge reviews

# Judge review — georgia/jefferson/84001119

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga13 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: foundation piers render as oversized near-black blocks against the stuccoed brick piers in Photos 1-3, and the screened rear porch (Photo 3) is omitted
footprintProblem: none

Section 7 + Photos 1-4 viewed. Raised weatherboard Sand Hills cottage on piers, recessed full-front hexastyle Doric verandah with entablature, railing and wide central stair, boxed cornice/blind frieze band, centre trabeated entrance, 6/6 windows with dark louvered shutters, paired symmetrical interior chimneys and gable roof all match the photos. White siding/dark roof/shutter palette correct; pier colour is the material error. Sole candidate, score 37.4, 2.6 m, 16.6x14.4 m rectangle fits house plus full-front verandah.
Regression/detail check: shuttered windows regular, verandah columns evenly spaced, chimneys paired and embedded, no signage/dormers invented.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga13 Section 7 and Photos 1-4, rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: paired chimneys render as oversized near-black blocks versus the slimmer chimneys in Photos 1-3, and the added screened rear porch extends beyond the ML footprint rectangle
footprintProblem: none

Stage-5 fix verified: foundation piers are slimmed (0.6 m) and light stucco/trim-toned, matching the stuccoed brick piers, and the screened rear porch (deck, screen panels, columns, shed roof, steps) from Photo 3 is now present. Raised weatherboard cottage, recessed hexastyle Doric verandah, railing, wide stair, boxed cornice/blind frieze, trabeated entrance, shuttered 6/6 windows and gable roof all match photos. Sole candidate, score 37.4, 2.6 m; rectangle fits house plus verandah, rear-porch extension beyond it is documented, flagged in README.
Regression/detail check: shuttered windows regular, verandah columns evenly spaced, chimneys paired/embedded, no signage/dormers invented; no regression vs stage-3.
