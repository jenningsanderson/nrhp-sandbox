---
nrhp_ref: '84002936'
name: Ross, Dr. Robert M., House
state: new-mexico
county: eddy
city: Artesia
address: 1002 S. Roselawn Ave.
gers_id: 90062054-b29f-481e-9ff5-f783906923b9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.40019165
lat: 32.831474325
eave_height_m: 4.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002936
sculpt: sculpt.py
anchor:
  lon: -104.40019165
  lat: 32.831474325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b586f7c19e195ac0d95e0b7a6f6a40406dc08cce9e195ac075012f336c6a40403aeae8b89a195ac01098e2056c6a404081b053ac9a195ac009b5954d6f6a4040b586f7c19e195ac0d95e0b7a6f6a4040
  bbox:
  - -104.4003178
  - 32.8314216
  - -104.4000655
  - 32.831527
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002936 — Ross, Dr. Robert M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking southwest, east side). Dr Robert M. Ross House c.1904 1.5-story gabled cottage artificial stone Queen Anne, shed dormers north+south, bay window east end, porch inset NE corner, rectangular plan shingled roof/gables/dormers/bay, double-hung multi-pane upper, flared eaves, rock-face blocks rusticated quoins belt course sill level, open-work porch/terrace rail east, smooth lintels painted white, gazebo SE excluded.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `90062054-b29f-481e-9ff5-f783906923b9` v4, score 36.7, dist 3.3 m,
area 254.9 m², sources Microsoft ML Buildings.
Score 36.7 (>=34), 255m2 ML footprint 3.3m SW of point west side S. Roselawn even address front east (road evidence), E-W long trace converging with bay east/porch NE. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.40019165, 32.831474325), never the NRHP point
(-104.40006416099999, 32.83155498200006).

## Model / stages / palette / heights

1. Massing: rectangular stone cottage gable ridge E-W, east bay, NE porch.
2. Openings/features: east bay windows, entry, side windows.
3. Refinement: shed dormers N/S, belt course, terrace rail, chimney.

Heights eave 4.0 m / total 7.4 m: 1.5 stories gable/shed dormers from Section 7/photo.
Gaps/inference: Gazebo excluded; porch inset simplified.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 255 m2 E-W trace makes the cottage too long; east bay window and inset NE porch absent

Stage-5 changes: east bay window with angled sides and shingled hip roof; inset NE corner porch opened with columns and open-work rail; rear shed dormer with multi-pane sash; quoins; rear windows on core wall; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'too-big' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Oversize E-W trace corrected in massing: the cottage core is now the front two-thirds of the trace at full height with its bay, shed dormers, quoins and belt course, and the rear third is a lower muted tail addition, so the model no longer stretches far longer than the photo cottage. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002936 Ross, Dr. Robert M., House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002936-render.png`, 4 azimuths; stage-2 render `84002936-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/3/2.5/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 255 m2 E-W trace makes the cottage too long; east bay window and inset NE porch absent
footprintProblem: too-big

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story gabled artificial-stone cottage, white paint and shed dormers are gestured at, but rectangular plan is stretched, shingled bay/gables/dormers, multi-pane upper sashes, flared eaves, rusticated quoins, belt course and open-work porch rail do not read.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: gazebo correctly excluded; smooth lintels only banded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: east bay with angled sides, opened inset NE porch, rear shed dormer and quoins added. The 255 m2 E-W trace still stretches the cottage far longer than the photo massing.
Re-judge scores: 3/3.5/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Oversize E-W trace makes cottage too long
footprintProblem: too-big

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: cottage core with bay, shed dormers, quoins/belt and inset porch now front two-thirds with muted rear tail, but dormer/bay junction messy and oversize E-W trace remains.
Re-judge scores: 3.5/3.5/3/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Oversize E-W trace; messy dormer/bay junction
footprintProblem: too-big
