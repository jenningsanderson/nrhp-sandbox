---
nrhp_ref: 08000151
name: Fidelity National Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 200 N. Harvey Ave.
gers_id: 994724ce-5d95-4600-bb5c-0cdb22a419e4
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point error;
  corrected named Park Harvey footprint'
lon: -97.51762683
lat: 35.46905134
eave_height_m: 58
total_height_m: 61
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000151
sculpt: sculpt.py
anchor:
  lon: -97.51762683
  lat: 35.46905134
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003dc626431f6158c0a5df19c80ebc41408ec646c5246158c0e6fcb90d0fbc414035da05de246158c007561f590abc41408edd4fd7246158c02739bb1006bc41406b24ae08236158c08c46e3f505bc4140491520651f6158c02de285be05bc41408505f7031e6158c074a8f0b105bc4140fd6607011e6158c0f1dd414706bc41408bf3dce71d6158c03ab995140ebc4140441669e21d6158c081655bbc0ebc41403dc626431f6158c0a5df19c80ebc4140
  bbox:
  - -97.5178752
  - 35.4689238
  - -97.517449
  - 35.4692094
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    error; corrected named Park Harvey footprint'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000151 — Fidelity National Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Eighteen-story International Style tower, rectangular 100x125 ft plus three-story east addition, grid facades, medium-brown enameled-aluminum spandrels, two-part awning windows, dark bands, light corner/ribbon panels dividing five bays, west entry, south canopy and granite ground floor. Mapillary not used.

## Match decision

Chosen GERS `994724ce-5d95-4600-bb5c-0cdb22a419e4` v1, corrected-coordinate match, dist 0.0 m, area 1159.0 m2, Overture name
"Park Harvey", sources ["OpenStreetMap"]. NRHP point is displaced north; corrected Park Harvey/Fidelity coordinate falls inside the named Park Harvey footprint, rejecting Oklahoma Natural Gas.
Anchor = footprint ring vertex-mean (-97.51762683, 35.46905134), never the NRHP point
([-97.51803862599996, 35.470925872000066]). Identity/evidence flags: identity_held: NRHP point error; corrected named Park Harvey footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.6 x 29.9 m frame at 178.4 degrees
   (footprint fill 0.99), roof/massing form `fidelity` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 18-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.62, 0.5, 0.38, 1], roof [0.35, 0.3, 0.26, 1], accent [0.25, 0.42, 0.52, 1], texture `metal`.
Heights eave 58 m / total 61 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point error; corrected named Park Harvey footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 08000151 Fidelity National Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point error; corrected named Park Harvey footprint
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Eighteen-story International Style tower, rectangular 100x125 ft plus three-story east addition, grid facades, medium-brown enameled-aluminum spandrels, two-part awning windows, dark bands, light corner/ribbon panels dividing five bays, west entry, south canopy and granite ground floor. Model: 1. Massing: footprint-rooted 37.6 x 29.9 m frame at 178.4 degrees (footprint fill 0.99), roof/massing form `fidelity` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 18-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: corrected-coordinate match, dist 0.0 m, area 1159.0 m2, Overture name "Park Harvey", sources ["OpenStreetMap"]. NRHP point is displaced north; corrected Park Harvey/Fidelity coordinate falls inside the named Park Harvey footprint, rejecting Oklahoma Natural Gas. Anchor = footprint ring vertex-mean ( Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point error; corrected named Park Harvey footprint
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Eighteen-story International Style tower, rectangular 100x125 ft plus three-story east addition, grid facades, medium-brown enameled-aluminum spandrels, two-part awning windows, dark bands, light corner/ribbon panels dividing five bays, west entry, south canopy and granite ground Stage-5 fix components: canopy (evidence-supported: canopy; unsupported/generic: none); triangles 7008->7298, bbox [38.6, 58, 33.2]->[38.6, 58, 33.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
