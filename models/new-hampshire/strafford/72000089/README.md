---
nrhp_ref: 72000089
name: Sullivan, Gen. John, House
state: new-hampshire
county: strafford
city: Durham
address: 23 New Market Rd.
gers_id: a87d8973-2e72-46ba-b288-6bb89bbee396
overture_version: 2
status: finished
held_reason: null
lon: -70.91689615
lat: 43.1306094125
eave_height_m: 6.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000089
sculpt: sculpt.py
anchor:
  lon: -70.91689615
  lat: 43.1306094125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b3f391efadba51c08e345df4ba90454094d11275b0ba51c0e71d02a2bb904540a07c30dfb0ba51c09c02f456b8904540a129e043aeba51c031dc6fa3b7904540ca32c4b1aeba51c0b60eb33cb490454078b06ab5acba51c0f112f7b3b3904540ef703b34acba51c0d2d336b4b79045405f686446aeba51c03dcca843b8904540b3f391efadba51c08e345df4ba904540
  bbox:
  - -70.9170454
  - 43.1304841
  - -70.9167605
  - 43.1307261
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 6e922b28-899d-42de-af6d-4ce3d3a2c0f5
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000089 — Sullivan, Gen. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; photos viewed)

Adams-Sullivan House 1729-41, wood two-story L-shaped frame, central chimney, gable roof, graduated clapboarding, front portion 38x28 ft, rear ell 26x13 ft at SW corner, center door with restored porch, two-story sun porch added at rear NW corner. 1968 NPS photo viewed: white clapboard, 5-bay front, center door with sidelights/transom and balcony porch above with balustrade + urn finials, dark shutters, steep roof. Text+Photos PDFs both digitized.

## Match decision

Top candidate score 85.5, dist 1.2 m, name-sim 0.67 'John Sullivan House', area 279.3 m2, OSM+ML; L-shaped footprint (NW block 13.1x11.3 + SE block 10x13.7) larger than nomination plan - modelled rooted in footprint, main block taken as NW 5-bay block, SE block as ell; size/orientation flagged identity_held for judge.
Chosen GERS `a87d8973-2e72-46ba-b288-6bb89bbee396` v2, score 85.5, dist 1.2 m,
area 279.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-70.91689615, 43.1306094125), never the NRHP point
(-70.91696469415014, 43.13072961686075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -10.4°),
   roof/tower/cupola massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, buttresses, chimneys, porch/steps, crosses
   as documented; lettering not modelled.

5. Fix round (judge HELD 3.00): main block shrunk to nomination 38x28 ft (11.6x8.5 m), rear ell shrunk to documented 26x13 ft (7.9x4.0 m) inside oversize L footprint; shutters offset to flank sash instead of covering it; documented two-storey rear sun porch added; ell openings regularised (3+2 bays).

Heights eave 6.2 m / total 10.2 m (stage 5: main ridge 9.0, ell eave 5.2/ridge 7.4, central chimney 10.2).
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 72000089 Sullivan, Gen. John, House
Judge agent: separate judge
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Ell block is far larger than documented 26x13-ft rear ell and shutter boxes are centred over front windows; shrink ell and offset shutters to window sides.
footprintProblem: too-big
White clapboard, steep gable, central chimney, 5-bay front and balcony porch match photo evidence.
Front door/window rhythm is regular, but dark shutter slabs partly cover the sash they should flank.
Two-storey sun porch is missing and ell openings are generic.
Footprint is oversize/L-shaped beyond nomination plan, so rooted massing distorts house proportions.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell door at the centre of the east ell face overlaps the centre ell window; move the door to a clear bay (ell also sits in the footprint's SE block, not the documented SW rear corner).
footprintProblem: too-big
Main block and ell now match documented 38x28 ft and 26x13 ft sizes inside the oversize L footprint; shutters flank rather than cover the regular five-bay front sash, and the two-storey rear sun porch is present.
No stage-3 window-regularity regression on the front; ell openings are regular apart from the door/window overlap.
Improvement vs prior 3.00.
