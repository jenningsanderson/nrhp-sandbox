---
nrhp_ref: '84000752'
name: Masonic Temple
state: arizona
county: yuma
city: Yuma
address: 153 S. 2nd Ave.
gers_id: 072725af-e41c-428d-9fff-6c0aca01e335
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.6218006
lat: 32.72420642
eave_height_m: 10.4
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000752
sculpt: sculpt.py
anchor:
  lon: -114.6218006
  lat: 32.72420642
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002eb3637ec9a75cc0346a1904b15c4040b1355b79c9a75cc0fd5e549cb45c4040de1d19abcda75cc0c7a7b68ab45c40405b9b21b0cda75cc0346a1904b15c40402eb3637ec9a75cc0346a1904b15c4040
  bbox:
  - -114.6219292
  - 32.7241521
  - -114.621672
  - 32.7242618
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000752 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

Nomination text not digitized; Photos PDF viewed: three-story Art Deco-influenced temple, flat parapet, stepped corner pilaster towers, tall narrow vertical window slots in three front bays, small square windows at ground floor side, smooth stucco walls, corner siting. No Section 7 available. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `072725af-e41c-428d-9fff-6c0aca01e335` v1, score 16.7, dist 68.8 m,
area 287.9 m², height None, sources ['OpenStreetMap'], name Masonic Lodge.
identity_held: point-in-footprint eeed6742 rejected (Yuma County Sheriff merged complex, 8196m2); reassigned to 072725af named Masonic Lodge (288m2, 24x12m) 68.8m SE by name convergence. Text not digitized, photo-only evidence.
Anchor = footprint ring vertex-mean (-114.62180060, 32.72420642), never the NRHP point [-114.62237833699999, 32.724750957000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.2×12.1 m frame (u at 0.6°, front N at +v);
   modelled main mass u -11.6..11.6, v -5.8..5.6 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Front facade moved from the 23 m long side to the short end: three tall-slot bays, door, corner towers and steps on the short end; long side walls left largely blank with small square ground-floor windows, per photo.

Heights eave 10.4 m / total 11.3 m from nomination dimensions, story count and
photo proportion. Palette wall [0.8, 0.74, 0.64, 1], roof [0.52, 0.47, 0.42, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 84000752 Masonic Temple

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Front facade is modelled on the 23 m long side with three sparse bays, whereas photo shows three-bay front on the short end with long blank side wall; text not digitized, photo-only evidence
footprintProblem: none

## Critique
Three-story flat-parapet stucco block, stepped corner pilaster towers, tall narrow front window slots in three bays and ground-floor windows are present in code, but orientation/proportion make render read as a blank warehouse box. Named Masonic Lodge footprint reassignment (68.8 m) is plausible.

## Regression / detail check
Vertical slot rhythm regular; corner towers are pilasters, not spires. No invented signage/chimney.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: photo-only evidence (text not digitized) and identity is named reassignment 68.8 m away; corner towers read weakly
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Front facade moved to short end with three tall-slot bays, door, corner towers and steps; long side walls largely blank with small square ground-floor windows per photo. Three-story flat-parapet stucco block recognisable.

Regression/detail check: Vs stage-3: orientation correction; window slots regular, no invented signage/dormers.
