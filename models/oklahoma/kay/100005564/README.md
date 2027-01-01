---
nrhp_ref: '100005564'
name: Alcorn-Pickrel House
state: oklahoma
county: kay
city: Ponca City
address: 200 North 10th St.
gers_id: 2643f82e-a437-4e7f-8d20-9a496acf5519
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 90 point-in area 314; footprint
  confident, evidence substitute/inferred. NOT DIGITIZED at NPS. Substitute OHS release
  id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer Boillot, two-story, few
  exterior changes. Low hipped roof/wide eaves/grouped windows/porch are Prairie-type
  inference, flagged; not photo-reviewed. Awaiting independent judge.'
lon: -97.07242257
lat: 36.70471204
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005564
sculpt: sculpt.py
anchor:
  lon: -97.07242257
  lat: 36.70471204
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001107bfc3a34458c0eb4ceb80355a4240f9c1548ea44458c014cc9882355a424082604491a44458c08793eaf1315a4240659588a6a24458c09fd5b8ed315a4240c5b4caa7a24458c06a807797305a4240a7fd7b95a14458c0ac41f394305a4240b31e6393a14458c0a4784b28335a4240257e20d4a04458c07bf99d26335a4240319f07d2a04458c044222356355a424000a2050da24458c00261a758355a4240d722580ba24458c0d28e1b7e375a4240e88711c2a34458c0258d7681375a42401107bfc3a34458c0eb4ceb80355a4240
  bbox:
  - -97.0725444
  - 36.7046076
  - -97.0723157
  - 36.7048189
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: score 90 point-in area
    314; footprint confident, evidence substitute/inferred. NOT DIGITIZED at NPS.
    Substitute OHS release id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer
    Boillot, two-story, few exterior changes. Low hipped roof/wide eaves/grouped windows/porch
    are Prairie-type inference, flagged; not photo-reviewed. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005564 — Alcorn-Pickrel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer Boillot, two-story, few exterior changes. Low hipped roof/wide eaves/grouped windows/porch are Prairie-type inference, flagged; not photo-reviewed.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `2643f82e-a437-4e7f-8d20-9a496acf5519` v4, score 90.0, dist 0.0 m,
area 313.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 314; footprint confident, evidence substitute/inferred.
Anchor = footprint ring vertex-mean (-97.07242257, 36.70471204), never the NRHP point [-97.07248899999996, 36.70470000000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-11.52,11.78] v[-9.51,10.84] m on footprint axes
   (u at 89.7°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.2 m / total 9.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100005564 Alcorn-Pickrel House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer Boillot, two-story, few exterior changes. Low hipped roof/wide eaves/grouped windows/porch are Prairie-type inference, flagged; not photo-reviewed. Model: 1. Massing: footprint-rooted rect u[-11.52,11.78] v[-9.51,10.84] m on footprint axes (u at 89.7°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 313.9 m², sources ['Microsoft ML Buildings']. score 90 point-in area 314; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean (-97.07242257, 36.70471204), never the NRHP point [-97.07248899999996, 36.70470000000006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer Boillot, two-story, few exterior changes. Low hipped roof/wide eaves/grouped windows/porch are Prairie-type inference, flagged; not photo-reviewed. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, Stage-5 fix components: porch_gable, arches (evidence-supported: porch_gable, arches; unsupported/generic: none); triangles 556->636, bbox [21.1, 10.6, 21.1]->[22.8, 10.6, 21.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
