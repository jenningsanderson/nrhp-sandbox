---
nrhp_ref: '100007543'
name: First Unitarian Church of Oklahoma City
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 600 NW 13th St
gers_id: f7c1a121-b275-4b14-995f-1b3ff06e24dd
overture_version: 2
status: finished
held_reason: null
lon: -97.52321471
lat: 35.48186574
eave_height_m: 10.5
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007543
sculpt: sculpt.py
anchor:
  lon: -97.52321471
  lat: 35.48186574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000dbc1887d826158c048e7b287acbd414002b04b9e7c6158c018265305a3bd4140277e3100796158c03e31fcf1a8bd4140454f255e796158c00e65a88aa9bd4140d46b6924786158c0de640a8cabbd41405cd372567a6158c0189f5d19afbd4140329644517b6158c036ec527eadbd41401b29006b7a6158c07ee60709acbd414032c456757b6158c0c17fa955aabd41402011aedb7b6158c049edeafaaabd4140c6979a4e7c6158c0798b2c3eaabd4140488787307e6158c02a86504aadbd4140ea4207b87b6158c02ec14e56b1bd414097a0d0fc7b6158c0ec8909c5b1bd414020cc92a57b6158c057827b54b2bd414002de5dc27c6158c01b1cdb21b4bd414079b29b197d6158c045e33f93b3bd41404fa61b727d6158c01b1cdb21b4bd4140d0d78750806158c065f4ed6eafbd414012de1e84806158c088cad0c2afbd4140dbc1887d826158c048e7b287acbd4140
  bbox:
  - -97.5235895
  - 35.4815375
  - -97.5229579
  - 35.4820597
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

# 100007543 — First Unitarian Church of Oklahoma City

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: built 1929 with 1958/1974 additions, Colonial Revival sanctuary/Daniel Hall, multi-light arched windows, prominent copper-clad spire and U-shaped footprint around an elevated courtyard. Mapillary not used.

## Match decision

Chosen GERS `f7c1a121-b275-4b14-995f-1b3ff06e24dd` v2, score 90.2, margin 86.8 over next coordinator candidate, dist 4.8 m, area 1410.9 m2, Overture name
"First Unitarian Church of Oklahoma City", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52321471, 35.48186574), never the NRHP point
([-97.52324960704043, 35.48185232855684]). Identity/evidence flags: identity confident by exact name/proximity; evidence_held: nomination not digitized; courtyard plan simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.0 x 38.3 m frame at -45.0 degrees
   (footprint fill 0.76), roof/massing form `unitarian` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.36, 0.34, 0.33, 1], accent [0.35, 0.62, 0.58, 1], texture `brick`.
Heights eave 10.5 m / total 17.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100007543 First Unitarian Church of Oklahoma City
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/4 = 3.50
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: built 1929 with 1958/1974 additions, Colonial Revival sanctuary/Daniel Hall, multi-light arched windows, prominent copper-clad spire and U-shaped footprint around an elevated courtyard. Model: 1. Massing: footprint-rooted 43.0 x 38.3 m frame at -45.0 degrees (footprint fill 0.76), roof/massing form `unitarian` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: score 90.2, margin 86.8 over next coordinator candidate, dist 4.8 m, area 1410.9 m2, Overture name "First Unitarian Church of Oklahoma City", sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings credit; secondary detail remains simplified, footprint fit 4)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: built 1929 with 1958/1974 additions, Colonial Revival sanctuary/Daniel Hall, multi-light arched windows, prominent copper-clad spire and U-shaped footprint around an elevated Stage-5 fix components: tower, arches (evidence-supported: tower, arches; unsupported/generic: none); triangles 1156->1270, bbox [58.0, 18.6, 58.0]->[58.0, 18.6, 58.0] m. Credit given only for: openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
