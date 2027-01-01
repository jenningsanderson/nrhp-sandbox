---
nrhp_ref: '100010404'
name: Clyde's Supermarket and T.G.&Y.
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1100 N. Walker Ave. and 429 NW 10th St.
gers_id: 31efd48a-51a7-464f-b1b1-b4e1842728b0
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: two-building complex,
  second T.G.&Y footprint not modelled; evidence_held: nomination not digitized'
lon: -97.52052785
lat: 35.4788696
eave_height_m: 6.5
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010404
sculpt: sculpt.py
anchor:
  lon: -97.52052785
  lat: 35.4788696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000031bdb32c4e6158c03d7fdaa84ebd4140945c0f70526158c0a891f1834ebd41404791b586526158c099c8169348bd414031bdb32c4e6158c0643f8ba548bd414031bdb32c4e6158c03d7fdaa84ebd4140
  bbox:
  - -97.520662
  - 35.4787773
  - -97.5203964
  - 35.478963
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: two-building
    complex, second T.G.&Y footprint not modelled; evidence_held: nomination not digitized'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010404 — Clyde's Supermarket and T.G.&Y.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: two Modern Commercial buildings built 1949/1950 with extensive glass storefronts, simple geometric forms and modular construction; Clyde's Supermarket had large windows and a barrel roof. Only the nearer matched supermarket footprint is modelled. Mapillary not used.

## Match decision

Chosen GERS `31efd48a-51a7-464f-b1b1-b4e1842728b0` v2, score 35.0, margin 7.9 over next coordinator candidate, dist 5.0 m, area 480.4 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52052785, 35.47886960), never the NRHP point
([-97.52069499999999, 35.47874100000007]). Identity/evidence flags: identity_held: two-building complex, second T.G.&Y footprint not modelled; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.8 x 19.9 m frame at 0.6 degrees
   (footprint fill 0.98), roof/massing form `clyde` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.78, 0.7, 0.58, 1], roof [0.55, 0.52, 0.48, 1], accent [0.25, 0.42, 0.52, 1], texture `concrete`.
Heights eave 6.5 m / total 8.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: two-building complex, second T.G.&Y footprint not modelled; evidence_held: nomination not digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100010404 Clyde's Supermarket and T.G.&Y.
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: two-building complex, second T.G.&Y footprint not modelled; evidence_held: nomination not digitized
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute evidence: two Modern Commercial buildings built 1949/1950 with extensive glass storefronts, simple geometric forms and modular construction; Clyde's Supermarket had large windows and a barrel roof. Only the nearer matched supermarket footprint is modelled. Model: 1. Massing: footprint-rooted 23.8 x 19.9 m frame at 0.6 degrees (footprint fill 0.98), roof/massing form `clyde` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/ch Match: score 35.0, margin 7.9 over next coordinator candidate, dist 5.0 m, area 480.4 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.52052785, 35.47886960), never the NR Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: two-building complex, second T.G.&Y footprint not modelled; evidence_held: nomination not digitized
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute evidence: two Modern Commercial buildings built 1949/1950 with extensive glass storefronts, simple geometric forms and modular construction; Clyde's Supermarket had large windows and a barrel roof. Only the nearer matched supermarket footprint is Stage-5 fix components: storefront, reveals (evidence-supported: storefront, reveals; unsupported/generic: none); triangles 726->774, bbox [24.6, 8.5, 22.1]->[24.6, 8.5, 22.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
