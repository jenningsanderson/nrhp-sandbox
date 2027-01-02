---
nrhp_ref: '14000991'
name: Albemarle Graded School-Central Elementary School
state: north-carolina
county: stanly
city: Albemarle
address: 219 E. North St.
gers_id: 01fcbf25-f34a-47fd-a1b5-85d8810af7da
overture_version: 1
status: finished
held_reason: null
lon: -80.19581531
lat: 35.35281484
eave_height_m: 7.4
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000991
  substitute_evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000991.pdf
sculpt: sculpt.py
anchor:
  lon: -80.19581531
  lat: 35.35281484
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000002338e4558c0c54c0e2f54f2624ad414000d52e5c8c0c54c069684d3d1cad4140580ee324830c54c0c88a2b781bad4140c925e9f5820c54c0c96bcaba24ad4140af2d97e8870c54c0e73cbe1825ad4140cc2f39a4870c54c0c64db27a2cad41408d63247b840c54c03160c9552cad41404513831b840c54c07cda3c693cad4140f471c8618b0c54c0b191da7a3cad4140185fb4c78b0c54c098c1189128ad414036dabb508a0c54c0211bed5d28ad41404e4a9c708a0c54c0117aec1d24ad41402338e4558c0c54c0e2f54f2624ad4140
  bbox:
  - -80.1960669
  - 35.3524008
  - -80.1954932
  - 35.3534082
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: 2aa873d4-d181-4d50-8e59-d6653f62d4ce F3
  rejudge_agent: 952da55d-1dbf-4f6c-9efd-e81fda5cf3af RJ3 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000991 — Albemarle Graded School-Central Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: judge stage-4 scores 3/3/3/3.5/3 = 3.10, HELD (see JUDGE.md); stage-5 fix below, awaiting re-judge.

## Evidence

Complex of four connected brick sections: 1900 school rebuilt 1921 as flat-roofed Classical Revival (eight window bays east/west, 9/9 upper, 6/6 lower, modillion cornice, terra-cotta coping), 1921 north classroom expansion, 1952 cafeteria/classroom addition, 1965 one-story flat-roofed classroom/auditorium addition south with window bands, west entrance portico/canopy and tall square smokestack. NPS Text PDF digitized and Section 7 read; Photos PDF not digitized, no photo viewed. Massing simplified to three footprint blocks.
Substitute evidence cited: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000991.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `01fcbf25-f34a-47fd-a1b5-85d8810af7da` v1, score 105.1, dist 0.0 m,
area 4201.8 m², sources OpenStreetMap.
Score 105.1 point-in-footprint, name-sim 0.60 'Albemarle Central School Apartments for Seniors', 4201.8m2 merged complex footprint.
Anchor = footprint ring vertex-mean (-80.19581531, 35.35281484), never the NRHP point [-80.19587399999995, 35.35282700000005].
Identity: confident match.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-18, 22, -1, 65, 7.4, 'flat', 8.0), (-20, 2, -16, -1, 7.0, 'flat', 7.6), (-23, 29, -46, -16, 4.2, 'flat', 5.4)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.
5. Fix round (stage-5, addressing the judge's largest discrepancy): four sections modelled separately at distinct heights/setbacks (1900/1921 main, 1921 north expansion, 1952 wing with deeper west setback, one-story hyphen, 1965 classroom/foyer + taller blind-walled auditorium); east lower bay row added (eight bays both floors east and west on the historic block); 1965 punched windows replaced with grouped window bands; documented entrances added/emphasised (1965 west foyer primary entrance with portico, long canopy, steps and railings; hyphen east door; 1952 east/north doors; 1965 south and auditorium east doors; no west door on the historic block, infilled 1921 per Section 7); invented interior chimney removed, smokestack kept at the auditorium NE corner in brick.

Palette wall [0.56, 0.33, 0.26, 1], roof [0.34, 0.34, 0.36, 1], accent [0.85, 0.82, 0.74, 1], texture brick.
Heights eave 7.4 m / total 11.5 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 14000991 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Four connected sections (1900/1921, 1921 north, 1952, 1965) are simplified to three uniform flat-roofed blocks on a 4,201.8 m2 merged complex footprint; the 1965 window bands become six punched windows and section height/material differences are erased.
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
West 8-bay x 2 rhythm matches Section 7 (read from real NPS text; photos placeholder), but east has 6 upper windows and no lower row, north/1952 elevations are largely blank, and there is no main entrance door on the historic block. Smokestack placement is approximate at the 1965 block edge and an interior chimney is invented. Rects sum ~4,530 m2, ~8% over footprint. Brick/coping palette credible.

## Regression / detail check
Openings regular, no regression; detail check: modillion band present, portico canopy present, but invented chimney and missing canopy/steps detail are unverified. Closest to pass in this tranche; needs per-section heights, east lower bays, 1965 bands and entrance treatment.

## Re-judge RJ3 (stage-5, independent — not the sculptor/fixer)
Final scores: 4/4/3.5/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Section-by-section layout/heights are reconstructed from Section 7 text alone (no photo viewed) on a 4,201.8 m2 merged complex footprint, and the 1965 window bands are single unmullioned glazing slabs up to 12 m wide.
footprintProblem: one-of-several
Critique: Stage-5 fix verified in sculpt.py and render: four sections at distinct heights/setbacks (1900/1921 main, 1921 north, 1952 wing, hyphen, 1965 classroom/foyer plus taller blind auditorium), eight bays both floors east and west on the historic block, grouped 1965 bands replacing punched windows, documented entrances/canopy/steps/railings added, invented interior chimney removed, square brick smokestack at auditorium NE corner. Rects sum ~4,306 m2, ~2.5% over footprint. Canopy is a simplified flat slab extending west beyond the footprint, as documented toward the sidewalk.
Regression/detail check: No regression vs stage-3; openings regular with consistent bay rhythm, no irregular/overlapping windows, no invented chimneys/dormers/signage. Pass bar met (mean>=3.5, none<3, footprint>=3).
