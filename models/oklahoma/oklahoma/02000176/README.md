---
nrhp_ref: '02000176'
name: Hightower Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 105 N. Hudson
gers_id: f9112961-6f97-42b2-b976-6d597fe73508
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.52011362
lat: 35.46963627
eave_height_m: 38
total_height_m: 42
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000176
sculpt: sculpt.py
anchor:
  lon: -97.52011362
  lat: 35.46963627
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000b38c1e09456158c0ada00ed022bc414055ad3bcc4d6158c089b0863023bc4140de793df34d6158c05dd438e51bbc4140c20d428a4b6158c08120e5cc1bbc41403f49cb924a6158c01be5aac31bbc41406353f87d496158c0b6a970ba1bbc41401c8d8d8a496158c0cfc364051abc41401d2334dd466158c0dbb39da51abc41400ca77114456158c0574513831bbc4140b38c1e09456158c0ada00ed022bc4140
  bbox:
  - -97.5203827
  - 35.4695441
  - -97.5198386
  - 35.4698239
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

# 02000176 — Hightower Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF present but not separately viewed)

Ten-story Classical Revival skyscraper with two-story limestone base/storefronts, wide entablature, seven-story brick shaft in three bays with pilasters, tenth-floor attic/parapet with cast-stone belt and decoration, and attached three-story west building. Mapillary not used.

## Match decision

Chosen GERS `f9112961-6f97-42b2-b976-6d597fe73508` v1, score 37.4, margin 18.4 over next coordinator candidate, dist 2.6 m, area 1281.4 m2, Overture name
null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check.
Anchor = footprint ring vertex-mean (-97.52011362, 35.46963627), never the NRHP point
([-97.52014142799999, 35.469842708000044]). Identity/evidence flags: identity confident; attached west portion/complex footprint simplified.

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.1 x 29.7 m frame at -1.5 degrees
   (footprint fill 0.86), roof/massing form `tower_classical` from the evidence above.
2. Openings/features: 9-bay principal rhythm and 10-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.62, 0.38, 0.28, 1], roof [0.35, 0.34, 0.34, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 38 m / total 42 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 02000176 Hightower Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ten-story Classical Revival skyscraper with two-story limestone base/storefronts, wide entablature, seven-story brick shaft in three bays with pilasters, tenth-floor attic/parapet with cast-stone belt and decoration, and attached three-story west building. Model: 1. Massing: footprint-rooted 48.1 x 29.7 m frame at -1.5 degrees (footprint fill 0.86), roof/massing form `tower_classical` from the evidence above. 2. Openings/features: 9-bay principal rhythm and 10-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, po Match: score 37.4, margin 18.4 over next coordinator candidate, dist 2.6 m, area 1281.4 m2, Overture name null, sources ["OpenStreetMap"]. Coordinator candidate retained after true-nearest/size/name check. Anchor = footprint ring vertex-mean (-97.52011362, 35.46963627), never the NRHP point ([-97.520141427 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex per README match record; modelled portion/identity needs footprint verification
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ten-story Classical Revival skyscraper with two-story limestone base/storefronts, wide entablature, seven-story brick shaft in three bays with pilasters, tenth-floor attic/parapet with cast-stone belt and decoration, and attached three-story west Stage-5 fix components: storefront, pilaster, reveals (evidence-supported: storefront, pilaster, reveals; unsupported/generic: none); triangles 4904->4958, bbox [49.4, 38.0, 31.3]->[49.4, 38.0, 31.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
