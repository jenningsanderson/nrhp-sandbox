---
nrhp_ref: 02001018
name: Hopewell Baptist Church
state: oklahoma
county: oklahoma
city: Edmond
address: 5801 NW 178th St.
gers_id: 330ee956-aa1d-4f80-b579-c7378585c857
overture_version: 3
status: finished
held_reason: null
lon: -97.62046727
lat: 35.65330295
eave_height_m: 4.5
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001018
sculpt: sculpt.py
anchor:
  lon: -97.62046727
  lat: 35.65330295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000081edfdeb56758c015f18c6c9dd341408b2a0d46b66758c05d19541b9cd341403e93fdf3b46758c069e1b20a9bd3414063a0c618b36758c025da441ca1d3414062dc0da2b56758c018546529a3d341408be5f10fb66758c0ad4786c1a1d3414055cf937cb66758c0241cc418a2d3414084acb882b76758c08b074ac09ed34140081edfdeb56758c015f18c6c9dd34140
  bbox:
  - -97.6205756
  - 35.653169
  - -97.6203062
  - 35.6534168
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 02001018 — Hopewell Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

1951 twelve-sided Organic church rising 80 ft to a decorative spire, composition-shingle conical roof, twelve exposed trusses, triangular crown skylight, slender steel-rod spire, angled fieldstone entry, corrugated-aluminum wainscot and continuous window band. Mapillary not used.

## Match decision

Chosen GERS `330ee956-aa1d-4f80-b579-c7378585c857` v3, score 39.1, margin 26.0 over next coordinator candidate, dist 0.9 m, area 353.4 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.62046727, 35.65330295), never the NRHP point
([-97.62048933799997, 35.653237164000075]). Identity/evidence flags: identity confident; truss/skylight detail simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.5 x 17.9 m frame at 63.4 degrees
   (footprint fill 0.84), roof/massing form `cone_church` from the evidence above.
2. Openings/features: 12-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.58, 0.52, 0.44, 1], roof [0.45, 0.38, 0.3, 1], accent [0.25, 0.42, 0.52, 1], texture `stone`.
Heights eave 4.5 m / total 24.4 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

## Judge reviews

# Judge — 02001018 Hopewell Baptist Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/4/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: conical twelve-sided form, spire and continuous window band read clearly; fieldstone entry/truss detail simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1951 twelve-sided Organic church rising 80 ft to a decorative spire, composition-shingle conical roof, twelve exposed trusses, triangular crown skylight, slender steel-rod spire, angled fieldstone entry, corrugated-aluminum wainscot and continuous window band. Model: 1. Massing: footprint-rooted 22.5 x 17.9 m frame at 63.4 degrees (footprint fill 0.84), roof/massing form `cone_church` from the evidence above. 2. Openings/features: 12-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/ Match: score 39.1, margin 26.0 over next coordinator candidate, dist 0.9 m, area 353.4 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.62046727, 35.65330295), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
