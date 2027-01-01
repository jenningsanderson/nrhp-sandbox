---
nrhp_ref: '100004742'
name: Harmony School
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1537 NE 24th St.
gers_id: 127da1f5-aefc-4b6d-a6f3-bb360b401ab7
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.48411883
lat: 35.4953054
eave_height_m: 10.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004742
sculpt: sculpt.py
anchor:
  lon: -97.48411883
  lat: 35.4953054
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000c01ce2c4fc5e58c04b8d751662bf4140716d4d5ff45e58c04b8d751662bf4140716d4d5ff45e58c0a1c096b267bf4140b62110f9f85e58c0a1c096b267bf4140b62110f9f85e58c06518778368bf41400eff44c0fc5e58c06518778368bf41400eff44c0fc5e58c03181b63066bf4140073cd5c6fd5e58c03181b63066bf4140073cd5c6fd5e58c0c300d3b36abf4140d6ae6422005f58c0c300d3b36abf4140d6ae6422005f58c0cddb227a63bf4140729307d8fd5e58c0cddb227a63bf4140729307d8fd5e58c0c718b38064bf4140c01ce2c4fc5e58c0c718b38064bf4140c01ce2c4fc5e58c04b8d751662bf4140
  bbox:
  - -97.4843832
  - 35.4951809
  - -97.4836653
  - 35.4954438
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

# 100004742 — Harmony School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Irregular flat-roof red-brick Classical Revival school about 210x80 ft, patterned brick/cast-stone accents, notched parapets/coping, five-bay south facade, entry bay with dark-brick bands, stepped parapet and HARMONY nameplate, banks of five windows with transoms and west auditorium wing linked by connector. Mapillary not used.

## Match decision

Chosen GERS `127da1f5-aefc-4b6d-a6f3-bb360b401ab7` v2, score 90.0, margin 81.9 over next coordinator candidate, dist 0.0 m, area 1284.4 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.48411883, 35.49530540), never the NRHP point
([-97.48402799999997, 35.495281000000034]). Identity/evidence flags: identity confident; complex footprint; nameplate lettering not modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted 57.9 x 25.9 m frame at 180.0 degrees
   (footprint fill 0.68), roof/massing form `harmony` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.38, 0.36, 0.35, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 10.5 m / total 11.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004742 Harmony School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Irregular flat-roof red-brick Classical Revival school about 210x80 ft, patterned brick/cast-stone accents, notched parapets/coping, five-bay south facade, entry bay with dark-brick bands, stepped parapet and HARMONY nameplate, banks of five windows with transoms and west auditorium wing linked by connector. Model: 1. Massing: footprint-rooted 57.9 x 25.9 m frame at 180.0 degrees (footprint fill 0.68), roof/massing form `harmony` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/towe Match: score 90.0, margin 81.9 over next coordinator candidate, dist 0.0 m, area 1284.4 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.48411883, 35.49530540), never the  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Irregular flat-roof red-brick Classical Revival school about 210x80 ft, patterned brick/cast-stone accents, notched parapets/coping, five-bay south facade, entry bay with dark-brick bands, stepped parapet and HARMONY nameplate, banks of five windows with transoms and west auditorium wing linked by Stage-5 fix components: parapet, reveals (evidence-supported: parapet, reveals; unsupported/generic: none); triangles 1152->1162, bbox [58.1, 11.7, 28.3]->[58.1, 11.7, 28.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
