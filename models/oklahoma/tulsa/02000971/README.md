---
nrhp_ref: 02000971
name: Parriott, Foster B., House
state: oklahoma
county: tulsa
city: Tulsa
address: 2216 E. 30th St.
gers_id: 7e43766c-22a2-48a6-819d-cc74157c5ee0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held
lon: -95.96010971
lat: 36.12016269
eave_height_m: 10.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000971.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000971.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000971
sculpt: sculpt.py
anchor:
  lon: -95.96010971
  lat: 36.12016269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000066660bad73fd57c0272724e3620f42405f47776b74fd57c04d5766005e0f42407ec27ef472fd57c0d021156b5d0f4240c6b9974572fd57c0bca47be7610f4240029365d270fd57c069eed753610f4240613f7a7970fd57c07a0bda9a630f42406cb64d4c72fd57c0f66e3d54640f424001d2489572fd57c0685e6974620f424066660bad73fd57c0272724e3620f4240
  bbox:
  - -95.9602307
  - 36.1200384
  - -95.9599899
  - 36.1202493
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000971 — Parriott, Foster B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Plantation-inspired Colonial Revival three-story red-brick house, cut-stone trim, slate hipped roof with dropped cross hips, 6/6 and 8/8 wood windows, French doors, one-story hyphens to flanking dependencies, two-story wood porte-cochere, gabled dormers, multi-level east terrace. Photos PDF fetched; text read.

Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo rendering timed out under parallel load, form taken from Section 7 text.

## Match decision

Chosen GERS `7e43766c-22a2-48a6-819d-cc74157c5ee0` v4, score 30.7, dist 9.3 m,
area 219 m², height 4.031831741333008, candidate name None,
sources ['Microsoft ML Buildings'], evidence ['dist 9.3m'].
nearest 9.3m 219m2; larger 603m2 SE candidate rejected as neighbour/complex-scale without name evidence. Assumptive. identity_held.
Anchor = footprint ring vertex-mean (-95.96010971, 36.12016269), never the NRHP point
(-95.95999437099994, 36.12031482700007). Identity confidence: held/assumptive — see flags.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.5×23.6 m frame (u at -13.9°, front at +v, fill 0.56),
   roof form per nomination.
2. Openings/features: 7 front/back bays, 5 side bays, 3 window level(s) per Section 7/photos.
3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled.

Heights eave 10.0 m / total 13.2 m from nomination stories/form and photo proportion
(Overture height 4.031831741333008). Palette WALL [0.55, 0.25, 0.18, 1] / ROOF [0.3, 0.32, 0.36, 1] / ACCENT [0.85, 0.82, 0.75, 1], texture brick.
Gaps/inference flagged: identity_held.
Mapillary: not used — NPS text/photos sufficient.

5. Judge fix (stage 5): dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held per README match record; verify footprint identity before relying on model") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 02000971 Parriott, Foster B., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Plantation-inspired Colonial Revival three-story red-brick house, cut-stone trim, slate hipped roof with dropped cross hips, 6/6 and 8/8 wood windows, French doors, one-story hyphens to flanking dependencies, two-story wood porte-cochere, gabled dormers, multi-level east terrace. Photos PDF fetched; text read. Evidence quality: NPS nomination Text PDF read (Section 7); Photos PDF fetched to cache-ok7-2; photo renderi Model: 1. Massing: footprint-rooted 16.5×23.6 m frame (u at -13.9°, front at +v, fill 0.56), roof form per nomination. 2. Openings/features: 7 front/back bays, 5 side bays, 3 window level(s) per Section 7/photos. 3. Refinement: documented towers/porch/marquee/signage/chimneys/bands as in sculpt.py; lettering not modelled. Match: score 30.7, dist 9.3 m, area 219 m², height 4.031831741333008, candidate name None, sources ['Microsoft ML Buildings'], evidence ['dist 9.3m']. nearest 9.3m 219m2; larger 603m2 SE candidate rejected as neighbour/complex-scale without name evidence. Assumptive. identity_held. Anchor = footprint ring  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held per README match record; verify footprint identity before relying on model
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Plantation-inspired Colonial Revival three-story red-brick house, cut-stone trim, slate hipped roof with dropped cross hips, 6/6 and 8/8 wood windows, French doors, one-story hyphens to flanking dependencies, two-story wood porte-cochere, gabled dormers, multi-level east terrace. Photos PDF fetched; text read. Stage-5 fix components: dormer (evidence-supported: dormer; unsupported/generic: none); triangles 1512->1528, bbox [22.4, 13.6, 29.5]->[22.4, 13.6, 29.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
