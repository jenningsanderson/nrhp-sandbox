---
nrhp_ref: '80003282'
name: Cotton-Exchange Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 218 N. Harvey St.
gers_id: 2d4ce724-3c09-46dd-8773-6b6ecbfc83f0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51765737
lat: 35.46957598
eave_height_m: 34
total_height_m: 35.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003282
sculpt: sculpt.py
anchor:
  lon: -97.51765737
  lat: 35.46957598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005bb1bfec1e6158c02b9a18dc20bc4140e1687d80246158c084f9861d21bc4140e79b7e9a246158c0ff33942419bc4140703a6e9d246158c0dc4944f817bc4140b81a7edc236158c00ccee0ef17bc41404ef79562226158c0d61643de17bc4140ad7598e5216158c0c4d963d817bc41406ccec133216158c05f9e29cf17bc414002c57e051f6158c0596b28b517bc41400ee665031f6158c08e6445c318bc4140fca886fd1e6158c0c870862c1cbc4140afaf1af01e6158c0f6a0fbcd1fbc41405bb1bfec1e6158c02b9a18dc20bc4140
  bbox:
  - -97.5178598
  - 35.4694735
  - -97.5175125
  - 35.4697606
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003282 — Cotton-Exchange Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ten-story red-brick/limestone, 65x75 ft base; ornate north/west, ground square openings between limestone columns, middle eight floors bays of three windows with limestone spandrels/corner sheathing, top ornamental limestone with simulated torches; plain south/east.

## Match decision

Chosen GERS `2d4ce724-3c09-46dd-8773-6b6ecbfc83f0` v1, score 90.0, dist 0.0 m,
area 953.2 m², candidate name 'Court Plaza', sources ['OpenStreetMap'].
Footprint larger than 65x75 ft nomination base; modelled on footprint, flagged merged/oversize.
Anchor = footprint ring vertex-mean (-97.51765737, 35.46957598), never the NRHP point
(-97.51771904599997, 35.469722854000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.7×31.5 m block (u at 90°, front at +v), roof form per nomination/photo.
2. Openings/features: 7 front bays, 7 side bays, 10 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,baseband); sign lettering not modelled.

Heights eave 34 m / total 35.2 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("footprint too-big per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003282 Cotton-Exchange Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Ten-story red-brick/limestone, 65x75 ft base; ornate north/west, ground square openings between limestone columns, middle eight floors bays of three windows with limestone spandrels/corner sheathing, top ornamental limestone with simulated torches; plain south/east. Model: 1. Massing: footprint-rooted 31.7×31.5 m block (u at 90°, front at +v), roof form per nomination/photo. 2. Openings/features: 7 front bays, 7 side bays, 10 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,baseband); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 953.2 m², candidate name 'Court Plaza', sources ['OpenStreetMap']. Footprint larger than 65x75 ft nomination base; modelled on footprint, flagged merged/oversize. Anchor = footprint ring vertex-mean (-97.51765737, 35.46957598), never the NRHP point (-97.51771904599997, 3 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (17 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Ten-story red-brick/limestone, 65x75 ft base; ornate north/west, ground square openings between limestone columns, middle eight floors bays of three windows with limestone spandrels/corner sheathing, top ornamental limestone with simulated torches; plain Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 4012->4018, bbox [31.8, 35.2, 32.0]->[31.8, 35.2, 32.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
