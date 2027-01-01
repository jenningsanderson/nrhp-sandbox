---
nrhp_ref: '100006629'
name: Whittier School
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1900 NW 10th St.
gers_id: e650885a-cc13-4f3c-9358-6b83bdae508f
overture_version: 2
status: finished
held_reason: null
lon: -97.5437929
lat: 35.47832125
eave_height_m: 13.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006629
sculpt: sculpt.py
anchor:
  lon: -97.5437929
  lat: 35.47832125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000003c03d9a1d06258c09fb01fbd3cbd414053286618d26258c0b1edfec23cbd414023a4c920d26258c0a280481a37bd41402ac6f99bd06258c09043691437bd414060668e9bd06258c0a20a7f8637bd414003006ce5ca6258c0f0d5d86f37bd4140f7de84e7ca6258c079bf1b1c36bd4140696ff085c96258c067823c1636bd4140dab4087bc96258c0ed33c2363dbd414003e962d3ca6258c06ab1ca3b3dbd414098a839d4ca6258c0ed7b79a63cbd41403c03d9a1d06258c09fb01fbd3cbd4140
  bbox:
  - -97.5440752
  - 35.4782131
  - -97.5435474
  - 35.4784312
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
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

# 100006629 — Whittier School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute nomination excerpt: 1910 Classical Revival school with 1919/1923 additions, three stories, red brick, cast-stone pediments/cornices/subsills, painted metal mullions/panels and modest first-story auditorium at east end. Mapillary not used.

## Match decision

Chosen GERS `e650885a-cc13-4f3c-9358-6b83bdae508f` v2, score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 899.5 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.54379290, 35.47832125), never the NRHP point
([-97.54375899999997, 35.47833700000007]). Identity/evidence flags: identity confident by point-in footprint; evidence_held: nomination not digitized at NPS pdfhost.

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.6 x 23.0 m frame at -0.6 degrees
   (footprint fill 0.79), roof/massing form `whittier` from the evidence above.
2. Openings/features: 11-bay principal rhythm and 3-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 13.5 m / total 15.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

## Judge reviews

# Judge — 100006629 Whittier School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute nomination excerpt: 1910 Classical Revival school with 1919/1923 additions, three stories, red brick, cast-stone pediments/cornices/subsills, painted metal mullions/panels and modest first-story auditorium at east end. Model: 1. Massing: footprint-rooted 45.6 x 23.0 m frame at -0.6 degrees (footprint fill 0.79), roof/massing form `whittier` from the evidence above. 2. Openings/features: 11-bay principal rhythm and 3-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tow Match: score 90.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 899.5 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.54379290, 35.47832125), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
