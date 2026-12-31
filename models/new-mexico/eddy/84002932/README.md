---
nrhp_ref: '84002932'
name: Moore-Ward Cobblestone House
state: new-mexico
county: eddy
city: Artesia
address: 505 W. Richardson Ave.
gers_id: 77fd4da5-c433-4e4a-a8bf-d4699dee734a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.4029296
lat: 32.839717175
eave_height_m: 4.1
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002932
sculpt: sculpt.py
anchor:
  lon: -104.4029296
  lat: 32.839717175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da3ba3adca195ac09e978a8d796b40405e23939dc8195ac01be7806e796b4040b70fd484c8195ac0e34b4d277e6b40403328e494ca195ac0d13c80457e6b4040da3ba3adca195ac09e978a8d796b4040
  bbox:
  - -104.4029955
  - 32.8396433
  - -104.4028637
  - 32.839791
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002932 — Moore-Ward Cobblestone House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking southeast/south). Moore-Ward Cobblestone House 1905 small 1.5-story, porch inset across facade under high gabled roof large dormer front+rear, walls/porch base/supports entirely small round water-washed cobblestones, gables/dormers fish-scale shingles Queen Anne/California Bungalow folk vernacular. Photo: steep roof, wide front dormer oval window, inset porch cobble piers, chimney.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `77fd4da5-c433-4e4a-a8bf-d4699dee734a` v4, score 23.3, dist 16.7 m,
area 185.4 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 185m2 ML footprint 16.7m south of point south side W. Richardson odd address front north (road evidence); score 23.3. East candidate 647acc0e (280m2, 21.8m) rejected as larger neighbour, ambiguity flagged. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.4029296, 32.839717175), never the NRHP point
(-104.40299952299995, 32.83995812100005).

## Model / stages / palette / heights

1. Massing: cobblestone cottage high gabled roof, inset front porch.
2. Openings/features: front door/windows under porch, dormer windows oval vent.
3. Refinement: cobble porch piers, fish-scale gable band, chimney, steps.

Heights eave 4.1 m / total 8.0 m: 1.5 stories high gable/dormer from Section 7/photo.
Gaps/inference: Cobble texture approximated stone; rear dormer inferred from text.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Cobblestone walls/porch piers render as smooth dark stone; identity ambiguous (185 m2 trace 16.7 m from point, larger neighbour rejected)

Stage-5 changes: cobblestone identity: warm water-washed wall tone, coursed cobble rows modelled on the porch piers and along the porch base/foundation (was smooth dark stone); oval dormer window; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'offset' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Cobblestone walls modelled: regular coursed rows of alternating-tone cobble blocks across the front and side walls (skipping openings), matching the porch piers/base; oval dormer window enlarged with a trim ring; gables finished as fish-scale shingles (roof tone) against the cobble walls. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002932 Moore-Ward Cobblestone House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002932-render.png`, 4 azimuths; stage-2 render `84002932-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Cobblestone walls/porch piers render as smooth dark stone; identity ambiguous (185 m2 trace 16.7 m from point, larger neighbour rejected)
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Small 1.5-story high-gabled house with large front/rear dormers and inset facade porch matches photo massing, but the defining small round water-washed cobblestones, fish-scale gable/dormer shingles and oval dormer window are absent, so material identity fails.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: porch base/supports should be cobble; rear dormer inferred from text. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: coursed cobble rows now modelled on porch piers/base with warmer wall tone and dark sash. Main walls still read smooth rather than small round cobblestones, oval dormer window weak, and identity remains ambiguous on the offset trace.
Re-judge scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Cobblestone walls still smooth; offset/ambiguous footprint identity
footprintProblem: offset

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: coursed cobble rows now on front/side walls and porch piers with inset porch and large dormers, but cobble coverage partial, oval dormer window weak, offset identity ambiguous.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Partial cobble coverage; offset/ambiguous footprint
footprintProblem: offset
