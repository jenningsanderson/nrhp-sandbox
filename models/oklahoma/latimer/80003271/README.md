---
nrhp_ref: '80003271'
name: Rosenstein Building
state: oklahoma
county: latimer
city: Wilburton
address: 111 E. Main St.
gers_id: ce595d1b-1eb1-4666-8d47-a16bb4c00d3c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.299282
lat: 34.920285
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003271.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003271.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003271
sculpt: sculpt.py
anchor:
  lon: -95.299282
  lat: 34.920285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000007aa5d18929d357c0db72897ec8754140acdff19224d357c0c963bc9cc8754140887c3c9924d357c00fc29261cb754140280f0bb526d357c05688fd54cb75414057aab0be26d357c09cb28982cf75414080c7010528d357c060f6fc7acf7541406f8a22ff27d357c07f0173e3cc754140a49de45828d357c0c1c2eee0cc754140519f895528d357c05c8dec4acb75414056421c9029d357c021d15f43cb7541407aa5d18929d357c0db72897ec8754140
  bbox:
  - -95.299412
  - 34.920181
  - -95.299107
  - 34.920395
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003271 — Rosenstein Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 + Photo viewed: 1905 Rosenstein/Otasco, 80x50ft two-story brick Main St block painted pale green, name/year on facade, decorative brick entablature/parapet with stepped center, awning+sign between floors, second-story arched windows brick relieving arches/keystones (7 across photo), altered storefronts ground floor, adjoins 1-story east/2-story west (not modelled).

## Match decision

Chosen GERS `ce595d1b-1eb1-4666-8d47-a16bb4c00d3c` v4, score 36.8, dist 3.2 m,
area 369 m², sources Microsoft ML Buildings, evidence ['dist 3.2m'].
score 36.8 dist 3.2m area 369.0m2 margin 12.9; footprint 27.7x23.4m larger than documented 24.4x15.2m - merged/too-big row footprint, modelled block inset, flagged. Anchor = footprint ring vertex-mean (-95.299282, 34.920285), never the NRHP point
(-95.29932758499996, 34.920153382000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-11.8,15.8]
   v[-11.4,12.1], u at 0.8°,
   eave 7.6 m / total 8.4 m; roof/form per evidence in sculpt.py.
2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2).
3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3);
   lettering not modelled. Palette wall [0.72, 0.78, 0.68, 1] roof [0.35, 0.33, 0.31, 1] accent [0.3, 0.28, 0.25, 1],
   texture brick.

Gaps/inference: footprint too-big/merged vs 80x50ft; awaiting independent judge. Unseen elevations follow documented rhythm.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint too-big/merged vs 80x50ft; arched second-story windows offset/detached in render") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80003271 Rosenstein Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint too-big/merged vs 80x50ft; arched second-story windows offset/detached in render
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + Photo viewed: 1905 Rosenstein/Otasco, 80x50ft two-story brick Main St block painted pale green, name/year on facade, decorative brick entablature/parapet with stepped center, awning+sign between floors, second-story arched windows brick relieving arches/keystones (7 across photo), altered storefronts ground floor, adjoins 1-story east/2-story west (not modelled). Model: 1. Massing: footprint-rooted rect u[-11.8,15.8] v[-11.4,12.1], u at 0.8°, eave 7.6 m / total 8.4 m; roof/form per evidence in sculpt.py. 2. Openings: explicit bay rhythm, doors/windows per Section 7/photos (sculpt.py stage 2). 3. Refinement: documented porch/tower/bands/chimneys/dormers/signage (stage 3); lettering not Match: score 36.8, dist 3.2 m, area 369 m², sources Microsoft ML Buildings, evidence ['dist 3.2m']. score 36.8 dist 3.2m area 369.0m2 margin 12.9; footprint 27.7x23.4m larger than documented 24.4x15.2m - merged/too-big row footprint, modelled block inset, flagged. Anchor = footprint ring vertex-mean (-95.2 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/2/3/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: footprint too-big/merged vs 80x50ft; arched second-story windows offset/detached in render
footprintProblem: too-big
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band and awning brackets; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
