---
nrhp_ref: '100006876'
name: Federal Building and United States Court House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 200 NW 4th St.
gers_id: b66087cb-9ef2-49e8-94a8-c79481526134
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point wrong;
  evidence_held: nomination not digitized; federal-complex block selected by address/form'
lon: -97.51709813
lat: 35.4716278
eave_height_m: 19.5
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006876.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006876.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006876
sculpt: sculpt.py
anchor:
  lon: -97.51709813
  lat: 35.4716278
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000297f52480d6158c0cd936b0a64bc414012ae36b5226158c0e473dd4a65bc4140120a5bfd226158c09d4e0d8f58bc41405e7b0b900d6158c0866e9b4e57bc4140297f52480d6158c0cd936b0a64bc4140
  bbox:
  - -97.5177606
  - 35.4714144
  - -97.5164357
  - 35.4718412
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
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    wrong; evidence_held: nomination not digitized; federal-complex block selected
    by address/form'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006876 — Federal Building and United States Court House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute GSA evidence: completed 1961, five-story Modern/Formalist federal courthouse in Indiana limestone and granite, central block slightly above flanking wings, facade colonnade from second story with thin rectangular engaged columns and recessed wall, recessed entrance with sawtooth limestone panels and side entrances/bas-reliefs. Mapillary not used.

## Match decision

Chosen GERS `b66087cb-9ef2-49e8-94a8-c79481526134` v2, corrected-coordinate match, dist 21.6 m, area 5099.4 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is far southeast and unusable; this is the large federal-complex block north of the older post office/courthouse at 200 NW 4th.
Anchor = footprint ring vertex-mean (-97.51709813, 35.47162780), never the NRHP point
([-97.30819074018022, 35.28179302181643]). Identity/evidence flags: identity_held: NRHP point wrong; evidence_held: nomination not digitized; federal-complex block selected by address/form.

## Model / stages / palette / heights

1. Massing: footprint-rooted 116.3 x 42.1 m frame at 178.0 degrees
   (footprint fill 1.00), roof/massing form `federal` from the evidence above.
2. Openings/features: 17-bay principal rhythm and 5-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.5, 0.48, 0.45, 1], accent [0.2, 0.22, 0.25, 1], texture `stone`.
Heights eave 19.5 m / total 21.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point wrong; evidence_held: nomination not digitized; federal-complex block selected by address/form") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100006876 Federal Building and United States Court House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point wrong; evidence_held: nomination not digitized; federal-complex block selected by address/form
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Substitute GSA evidence: completed 1961, five-story Modern/Formalist federal courthouse in Indiana limestone and granite, central block slightly above flanking wings, facade colonnade from second story with thin rectangular engaged columns and recessed wall, recessed entrance with sawtooth limestone panels and side entrances/bas-reliefs. Model: 1. Massing: footprint-rooted 116.3 x 42.1 m frame at 178.0 degrees (footprint fill 1.00), roof/massing form `federal` from the evidence above. 2. Openings/features: 17-bay principal rhythm and 5-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: corrected-coordinate match, dist 21.6 m, area 5099.4 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is far southeast and unusable; this is the large federal-complex block north of the older post office/courthouse at 200 NW 4th. Anchor = footprint ring vertex- Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point wrong; evidence_held: nomination not digitized; federal-complex block selected by address/form
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Substitute GSA evidence: completed 1961, five-story Modern/Formalist federal courthouse in Indiana limestone and granite, central block slightly above flanking wings, facade colonnade from second story with thin rectangular engaged columns and recessed wall, recessed entrance with sawtooth limestone panels and side Stage-5 fix components: pilaster, reveals (evidence-supported: pilaster, reveals; unsupported/generic: none); triangles 2510->2522, bbox [118.1, 19.5, 47.2]->[118.1, 19.5, 47.2] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
