---
nrhp_ref: '84002939'
name: Robert, Sallie Chisum, House
state: new-mexico
county: eddy
city: Artesia
address: 801 W. Texas St.
gers_id: 2e2236ce-d32c-4afd-8f96-69088a97bdc7
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.40631026666667
lat: 32.84303495
eave_height_m: 4.2
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002939
sculpt: sculpt.py
anchor:
  lon: -104.40631026666667
  lat: 32.84303495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d6631179011a5ac095850a69e86b4040f3c1d77c011a5ac03755f7c8e66b40409591c4dcff195ac0a89a0fbee66b404030568ad3ff195ac0ac79e981ea6b404029907ea0011a5ac064b37e8eea6b4040706df2a5011a5ac02a45e169e86b4040d6631179011a5ac095850a69e86b4040
  bbox:
  - -104.4063506
  - 32.8429792
  - -104.4062394
  - 32.8430956
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002939 — Robert, Sallie Chisum, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking south/southwest). Sallie Chisum Robert House 1.5-story artificial stone Dutch Colonial Revival, gambrel roof large gabled dormers east+west, asphalt shingles wood siding/shingle gables dark red-brown, bay window three double-hung east, one-story segmental-arch arcaded porch piers across front, central door flanked wide windows segmental arches, rear service room/porches, rock-face warm brownish-grey smaller porch blocks smooth imposts/belt course, concrete porch floor/steps.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `2e2236ce-d32c-4afd-8f96-69088a97bdc7` v4, score 34.0, dist 6.0 m,
area 123.6 m², sources Microsoft ML Buildings.
Score 34.0 (>=34), 124m2 ML footprint 6.0m SE of point south side W. Texas St odd address front north (photo looking south, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean (-104.40631026666667, 32.84303495), never the NRHP point
(-104.40639771999997, 32.843131464000066).

## Model / stages / palette / heights

1. Massing: rectangular stone house gambrel roof front gable, arcaded porch.
2. Openings/features: central door wide flanking windows, east bay, dormer windows.
3. Refinement: porch piers/arch band, belt course, chimney, steps.

Heights eave 4.2 m / total 8.1 m: 1.5 stories gambrel/dormers from Section 7/photo.
Gaps/inference: Gambrel approximated steep gable + dormers; rear service room simplified.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Gambrel roof approximated as steep gable; segmental-arch arcaded porch arches and east bay window absent

Stage-5 changes: true gambrel profile in two slopes with dark red-brown gables (was a steep gable with a slab); segmental-arch arcaded porch openings with smooth imposts; east bay grounded with three double-hung windows; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Gambrel gables refinished in the documented dark red-brown shingle tone (roof material, lightened) instead of near-black accent triangles, with trim shingle courses and a gable sash so the profile reads; porch arcade arches lowered and narrowed toward the photo with the entablature dropped to match. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002939 Robert, Sallie Chisum, House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002939-render.png`, 4 azimuths; stage-2 render `84002939-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Gambrel roof approximated as steep gable; segmental-arch arcaded porch arches and east bay window absent
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story artificial-stone Dutch Colonial Revival massing, arcaded front porch piers, central door flanked by wide windows and large dormers are present in outline, but gambrel profile, bay with three double-hung windows, dark red-brown gable siding/shingles and smooth imposts/belt course are weak.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: rear service room/porches simplified; porch blocks should be smaller than wall blocks. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: true two-slope gambrel with dark red-brown gables, segmental-arch arcaded porch and grounded east bay now present. Gambrel gable planes render as dark triangles and arcade arches are taller/darker than photo.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Dark triangular gambrel gable planes vs photo profile
footprintProblem: none

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: gambrel in dark red-brown with segmental arcaded porch and east bay, arches lowered, but gambrel profile reads as plain steep roof, windows tall/narrow and a chimney floats in one azimuth.
Re-judge scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Gambrel profile and tall windows vs photo; floating chimney
footprintProblem: none
