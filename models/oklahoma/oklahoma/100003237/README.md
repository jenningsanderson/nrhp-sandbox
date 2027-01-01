---
nrhp_ref: '100003237'
name: Slaughter, Dr. W.H., House
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 3101 NE 50th St.
gers_id: cd02b500-441e-4ea2-bc5d-d0a9419821be
overture_version: 2
status: finished
held_reason: null
lon: -97.45643517
lat: 35.52292523
eave_height_m: 8.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003237.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003237.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003237
sculpt: sculpt.py
anchor:
  lon: -97.45643517
  lat: 35.52292523
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000449550b0355d58c0493f2b7af1c24140449550b0355d58c02bf86d88f1c241404f26c9ce365d58c0c0b74489f1c241404f26c9ce365d58c04fe8f527f1c2414007431d56385d58c0e4a7cc28f1c24140d1a28856385d58c0f7329b11efc241401f29c709385d58c0f7329b11efc24140e988320a385d58c0f80ac160edc2414079605b9a365d58c0634bea5fedc24140c642be95365d58c063658fabecc241404a0d6d00365d58c09f211cb3ecc241403eec8502365d58c0510e0b5aedc2414050cd40c0355d58c0510e0b5aedc241401a2dacc0355d58c0287bf07fecc24140747b4963345d58c093bb197fecc24140155c0762345d58c00ecb55e2f0c2414020634914355d58c0a38a2ce3f0c24140cd64ee10355d58c067fcb1fff0c2414020634914355d58c0b47f5479f1c24140449550b0355d58c0493f2b7af1c24140
  bbox:
  - -97.4565636
  - 35.5228423
  - -97.4563222
  - 35.5229961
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

# 100003237 — Slaughter, Dr. W.H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Two-and-half-story Craftsman house over raised basement, about 64x51 ft including porches, low-pitched cross-gabled composition roof, uncut uncoursed brown rubble-stone walls, broad south/east wrap porch with massive posts and solid balustrades, battered corners, brick arches with stone keystones and steel casements. Mapillary not used.

## Match decision

Chosen GERS `cd02b500-441e-4ea2-bc5d-d0a9419821be` v2, score 90.0, margin 69.3 over next coordinator candidate, dist 0.0 m, area 307.5 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.45643517, 35.52292523), never the NRHP point
([-97.45644999999996, 35.52293100000003]). Identity/evidence flags: identity confident; porch plan simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.4 x 16.6 m frame at 179.9 degrees
   (footprint fill 0.83), roof/massing form `slaughter` from the evidence above.
2. Openings/features: 6-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.48, 0.36, 0.26, 1], roof [0.35, 0.3, 0.26, 1], accent [0.55, 0.3, 0.24, 1], texture `stone`.
Heights eave 8.5 m / total 11.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

## Judge reviews

# Judge — 100003237 Slaughter, Dr. W.H., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-and-half-story Craftsman house over raised basement, about 64x51 ft including porches, low-pitched cross-gabled composition roof, uncut uncoursed brown rubble-stone walls, broad south/east wrap porch with massive posts and solid balustrades, battered corners, brick arches with stone keystones and steel casements. Model: 1. Massing: footprint-rooted 21.4 x 16.6 m frame at 179.9 degrees (footprint fill 0.83), roof/massing form `slaughter` from the evidence above. 2. Openings/features: 6-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: score 90.0, margin 69.3 over next coordinator candidate, dist 0.0 m, area 307.5 m2, Overture name null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.45643517, 35.52292523), never Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
