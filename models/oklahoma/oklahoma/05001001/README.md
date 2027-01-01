---
nrhp_ref: '05001001'
name: Sieber Grocery and Apartment Hotel
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1305-1313 N. Hudson Ave.
gers_id: 91eb477f-ead8-470c-a73d-b14aa710644b
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point error;
  corrected-coordinate footprint; two-building complex simplified within chosen footprint'
lon: -97.51929053
lat: 35.48147804
eave_height_m: 19.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001001.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001001.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001001
sculpt: sculpt.py
anchor:
  lon: -97.51929053
  lat: 35.48147804
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e21e4b1f3a6158c0ac973a23a5bd41401b3c5d273f6158c0760eaf35a5bd4140d45ee9213f6158c09ec02acd9cbd41402afcbe243a6158c03985f0c39cbd4140e21e4b1f3a6158c01f93d629a0bd4140cf62ced83c6158c01f93d629a0bd414088855ad33c6158c054ce7234a2bd41409b41d7193a6158c08957fe21a2bd4140e21e4b1f3a6158c0ac973a23a5bd4140
  bbox:
  - -97.5194796
  - 35.4813466
  - -97.5191712
  - 35.4816043
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    error; corrected-coordinate footprint; two-building complex simplified within
    chosen footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001001 — Sieber Grocery and Apartment Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Two buildings divided by a narrow walkway: 1922 two-story L-shaped red-brick flat-roof grocery and 1928 six-story U-shaped brick apartment hotel with cast-stone ornament, courtyard entry, belt courses, coping, pediments and pilasters. Mapillary not used.

## Match decision

Chosen GERS `91eb477f-ead8-470c-a73d-b14aa710644b` v2, corrected-coordinate match, dist 0.0 m, area 684.6 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is displaced northeast; corrected 1305 N. Hudson coordinate falls inside this footprint, rejecting the nearer-to-NRHP-point apartment block.
Anchor = footprint ring vertex-mean (-97.51929053, 35.48147804), never the NRHP point
([-97.51636229599995, 35.483590469000035]). Identity/evidence flags: identity_held: NRHP point error; corrected-coordinate footprint; two-building complex simplified within chosen footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.8 x 27.4 m frame at -90.3 degrees
   (footprint fill 0.86), roof/massing form `sieber` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 6-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.32, 0.31, 0.31, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 19.5 m / total 21.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point error; corrected-coordinate footprint; two-building complex simplified within chosen footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 05001001 Sieber Grocery and Apartment Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point error; corrected-coordinate footprint; two-building complex simplified within chosen footprint
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two buildings divided by a narrow walkway: 1922 two-story L-shaped red-brick flat-roof grocery and 1928 six-story U-shaped brick apartment hotel with cast-stone ornament, courtyard entry, belt courses, coping, pediments and pilasters. Model: 1. Massing: footprint-rooted 27.8 x 27.4 m frame at -90.3 degrees (footprint fill 0.86), roof/massing form `sieber` from the evidence above. 2. Openings/features: 7-bay principal rhythm and 6-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower Match: corrected-coordinate match, dist 0.0 m, area 684.6 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is displaced northeast; corrected 1305 N. Hudson coordinate falls inside this footprint, rejecting the nearer-to-NRHP-point apartment block. Anchor = footprint r Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point error; corrected-coordinate footprint; two-building complex simplified within chosen footprint
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two buildings divided by a narrow walkway: 1922 two-story L-shaped red-brick flat-roof grocery and 1928 six-story U-shaped brick apartment hotel with cast-stone ornament, courtyard entry, belt courses, coping, pediments and Stage-5 fix components: pilaster, reveals (evidence-supported: pilaster, reveals; unsupported/generic: none); triangles 3000->3012, bbox [28.7, 19.5, 28.2]->[28.7, 19.5, 28.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
