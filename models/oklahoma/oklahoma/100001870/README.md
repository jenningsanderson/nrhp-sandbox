---
nrhp_ref: '100001870'
name: Richardson, Edward, Building
state: oklahoma
county: oklahoma
city: Arcadia
address: 101 Main St.
gers_id: f0980480-dbb2-43b2-a765-3c2ce4f6a31f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.3254512
lat: 35.6624856
eave_height_m: 5.5
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001870
sculpt: sculpt.py
anchor:
  lon: -97.3254512
  lat: 35.6624856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa059bdfd55458c0314a86d2cdd4414039c082ead55458c0ce76e0f7cad441402933ef82d25458c0f7c77bd5cad441409a780778d25458c05b9b21b0cdd44140aa059bdfd55458c0314a86d2cdd44140
  bbox:
  - -97.3255564
  - 35.66244
  - -97.325346
  - 35.6625312
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001870 — Richardson, Edward, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

One-and-half-story rectangular masonry building about 65x25 ft, wood-framed gable roof, stepped stone parapet/false front, recessed centered storefront door flanked by large fixed windows, sandstone original portion, stucco clay-tile rear addition, corrugated-metal sidewalk canopy on steel pipe columns and chimney. Mapillary not used.

## Match decision

Chosen GERS `f0980480-dbb2-43b2-a765-3c2ce4f6a31f` v2, score 90.0, margin 68.3 over next coordinator candidate, dist 0.0 m, area 181.1 m2, Overture name
null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.32545120, 35.66248560), never the NRHP point
([-97.32542299999994, 35.66249400000004]). Identity/evidence flags: identity confident; appended garage/complex edge simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4 x 9.4 m frame at 178.6 degrees
   (footprint fill 1.00), roof/massing form `richardson` from the evidence above.
2. Openings/features: 3-bay principal rhythm and 1-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.58, 0.52, 0.44, 1], roof [0.48, 0.42, 0.36, 1], accent [0.72, 0.66, 0.55, 1], texture `stone`.
Heights eave 5.5 m / total 7.5 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100001870 Richardson, Edward, Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: One-and-half-story rectangular masonry building about 65x25 ft, wood-framed gable roof, stepped stone parapet/false front, recessed centered storefront door flanked by large fixed windows, sandstone original portion, stucco clay-tile rear addition, corrugated-metal sidewalk canopy on steel pipe columns and chimney. Model: 1. Massing: footprint-rooted 18.4 x 9.4 m frame at 178.6 degrees (footprint fill 1.00), roof/massing form `richardson` from the evidence above. 2. Openings/features: 3-bay principal rhythm and 1-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/to Match: score 90.0, margin 68.3 over next coordinator candidate, dist 0.0 m, area 181.1 m2, Overture name null, sources ["OpenStreetMap", "Microsoft ML Buildings"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.32545120, 35.66248560), never the N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: One-and-half-story rectangular masonry building about 65x25 ft, wood-framed gable roof, stepped stone parapet/false front, recessed centered storefront door flanked by large fixed windows, sandstone original portion, stucco clay-tile rear addition, corrugated-metal sidewalk canopy on steel pipe columns and Stage-5 fix components: storefront, canopy, parapet, reveals (evidence-supported: storefront, canopy, parapet, reveals; unsupported/generic: none); triangles 668->866, bbox [21.5, 8.3, 10.6]->[21.5, 8.3, 12.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
