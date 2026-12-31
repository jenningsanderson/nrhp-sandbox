---
nrhp_ref: '84002928'
name: Lukins, F. L., House
state: new-mexico
county: eddy
city: Artesia
address: 801 W. Richardson Ave.
gers_id: d75786d1-efd7-469b-9612-d343ae9e653f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.40631880000001
lat: 32.8397292
eave_height_m: 3.8
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002928
sculpt: sculpt.py
anchor:
  lon: -104.40631880000001
  lat: 32.8397292
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000088951b56021a5ac0302b14e97e6b40407c8b3d6a021a5ac09e4fd31d7a6b4040e8ba95ca001a5ac03f19880a7a6b4040acfe08c3001a5ac0323784cf7b6b40408fff0241001a5ac020faa4c97b6b4040d6c56d34001a5ac0bfb7e9cf7e6b404088951b56021a5ac0302b14e97e6b4040
  bbox:
  - -104.4063974
  - 32.8396619
  - -104.4062625
  - 32.8398105
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002928 — Lukins, F. L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking southwest). F.L. Lukins one-story artificial stone Queen Anne, projecting angular entrance recessed under corner porch wooden Doric columns, rectangular plan small east wing, hipped asbestos roof two small dormers pitch up at eaves, clapboard rear, rock-face black penciled mortar smooth lintels/sills belt course near foundation.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `d75786d1-efd7-469b-9612-d343ae9e653f` v4, score 32.2, dist 7.8 m,
area 177.4 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 177m2 ML footprint 7.8m SE of point south side W. Richardson odd address front north (road evidence); score 32.2. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.40631880000001, 32.8397292), never the NRHP point
(-104.40641934899998, 32.83988416900007).

## Model / stages / palette / heights

1. Massing: rectangular stone house hipped roof, east wing, corner porch.
2. Openings/features: angular corner entry, windows front/sides.
3. Refinement: Doric porch columns, two dormers, belt course, chimney.

Heights eave 3.8 m / total 6.3 m: One story + hip/dormers from Section 7/photo.
Gaps/inference: Angular entry simplified to angled porch mass.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Projecting angular entrance under corner porch absent; two small dormers oversized as gablets

Stage-5 changes: projecting angular entrance built under the Doric corner porch with its door; front/side windows reattached to core and wing walls (were floating on the envelope); dormers reduced to documented small scale; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Belt course rebuilt as a strong dark foundation band with a trim sill course above it; black penciled mortar modelled as regular dark coursing lines on the artificial-stone walls; clapboard rear given a proud boarded panel with horizontal shadow lines and its sash re-set on that plane; east wing muted so the stone block reads first. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002928 Lukins, F. L., House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002928-render.png`, 4 azimuths; stage-2 render `84002928-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/2.5/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Projecting angular entrance under corner porch absent; two small dormers oversized as gablets
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story artificial-stone Queen Anne rectangular plan with east wing and hipped roof is broadly right, but Doric corner porch, angular entry, black penciled mortar, belt course near foundation and clapboard rear do not read; windows pale slabs.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: roof pitch upturn at eaves absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: projecting angular entrance now built under the Doric corner porch, dormers reduced to small scale, windows reattached to core/wing walls. Belt course/black penciled mortar and clapboard rear still do not read.
Re-judge scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Belt course, penciled mortar and clapboard rear absent
footprintProblem: none

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: angular entrance under Doric corner porch, small dormers, dark foundation belt and coursing lines now read, but coursing is log-like/over-regular and clapboard rear not distinct.
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Over-regular coursing; clapboard rear indistinct
footprintProblem: none
