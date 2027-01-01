---
nrhp_ref: '100004179'
name: Stonegate Elementary School
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 2525 NW 112th St.
gers_id: 04c68233-8950-4e45-b4a5-d8195254b3c7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.560216
lat: 35.58413682
eave_height_m: 4.8
total_height_m: 6.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004179
sculpt: sculpt.py
anchor:
  lon: -97.560216
  lat: 35.58413682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000003f41182ee16358c0d6a71c93c5ca4140cee15aede16358c0d2c20a5cc3ca414072080bdddb6358c0b7ef517fbdca41408a4d7512db6358c0e5af3500c0ca4140a958eb7ad86358c0b7c13f5bbdca41405c1a6437d86358c03f5d9324beca4140ed9e3c2cd46358c02a6fec7ebaca4140d0d0e407d36358c04cdd3aa4bdca4140764364a2d26358c0b7c13f5bbdca414059750c7ed16358c06e4b89c9c0ca4140c12a2856d76358c0eefd5767c6ca414027947483d76358c00083eedcc5ca4140f7b0170ad86358c0eefd5767c6ca41408537b57dd96358c0139e2ba5c2ca4140a2050da2da6358c0fbcbeec9c3ca414068f62fffd76358c092e86514cbca414055c7855eda6358c0f0d0c144cdca4140fb1f60adda6358c0af9fb426ccca4140a5373701e16358c095e9e115d2ca4140ce548847e26358c0b484c65dceca41405c829dace26358c0a2a30ba0ceca4140bb25dea6e46358c08d316601c9ca41403f41182ee16358c0d6a71c93c5ca4140
  bbox:
  - -97.5608308
  - 35.5838164
  - -97.5596614
  - 35.5845363
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004179 — Stonegate Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

One-story Modern Movement school, flat roof, red-orange brick, wide soffit/deep fascia, taller west Cafetorium with cast-stone parapet cap, inset pilasters and five bays, inset entrance, colonnade of twenty steel columns with transite canopy and classroom vertical panels/doors. Mapillary not used.

## Match decision

Chosen GERS `04c68233-8950-4e45-b4a5-d8195254b3c7` v2, score 90.0, margin 87.6 over next coordinator candidate, dist 0.0 m, area 3654.6 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.56021600, 35.58413682), never the NRHP point
([-97.56034499999998, 35.584149000000025]). Identity/evidence flags: identity confident; long complex footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted 94.7 x 45.0 m frame at 149.5 degrees
   (footprint fill 0.69), roof/massing form `stonegate` from the evidence above.
2. Openings/features: 16-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.68, 0.36, 0.24, 1], roof [0.4, 0.38, 0.36, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 4.8 m / total 6.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004179 Stonegate Elementary School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-story Modern Movement school, flat roof, red-orange brick, wide soffit/deep fascia, taller west Cafetorium with cast-stone parapet cap, inset pilasters and five bays, inset entrance, colonnade of twenty steel columns with transite canopy and classroom vertical panels/doors. Model: 1. Massing: footprint-rooted 94.7 x 45.0 m frame at 149.5 degrees (footprint fill 0.69), roof/massing form `stonegate` from the evidence above. 2. Openings/features: 16-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/t Match: score 90.0, margin 87.6 over next coordinator candidate, dist 0.0 m, area 3654.6 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.56021600, 35.58413682), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-story Modern Movement school, flat roof, red-orange brick, wide soffit/deep fascia, taller west Cafetorium with cast-stone parapet cap, inset pilasters and five bays, inset entrance, colonnade of twenty steel columns with transite canopy and classroom vertical Stage-5 fix components: canopy, parapet, pilaster, reveals (evidence-supported: canopy, parapet, pilaster, reveals; unsupported/generic: none); triangles 1768->2506, bbox [105.8, 6.5, 87.1]->[105.8, 6.5, 87.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
