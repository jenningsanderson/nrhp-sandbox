---
nrhp_ref: '84002894'
name: Atkeson, Willie D., House
state: new-mexico
county: eddy
city: Artesia
address: 303 W. Grand Ave.
gers_id: 7085f4cd-d042-49ba-85e8-8a94dcee65fb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.39868936
lat: 32.83876731
eave_height_m: 4.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002894.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002894.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002894
sculpt: sculpt.py
anchor:
  lon: -104.39868936
  lat: 32.83876731
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002e4a1aed82195ac0ae2990d9596b40402e782c1183195ac0249639025d6b4040a6dcd84782195ac09509641b5d6b40406a4e5e6482195ac09a4a9a9a5f6b4040ab37b41284195ac0cfa513645f6b40405d3e480584195ac0acbbc3375e6b404045b1266085195ac071d1240c5e6b4040c2001d4185195ac0786cba545b6b4040740415fa85195ac031783d3d5b6b4040800ef3e585195ac067d9ee79596b40402e4a1aed82195ac0ae2990d9596b4040
  bbox:
  - -104.3988023
  - 32.8386681
  - -104.3985767
  - 32.8388551
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 84002894 — Atkeson, Willie D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking southeast, north front). Atkeson House 1904 1.5-story hipped artificial stone Queen Anne, square plan porches inset NE+SE corners round-arch arcades concrete-brick piers open-work rail impost blocks, fish-scale shingles above arches, segmental-arch windows/doors concrete-brick lintels/sills, tall west chimney, rock-face blocks cement-grey brownish-grey bricks dark pink mortar, hip roof upturned eaves asbestos shingles, large front/rear dormers two small each side fish-scale, service building SW rear excluded.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `7085f4cd-d042-49ba-85e8-8a94dcee65fb` v4, score 23.0, dist 17.0 m,
area 274.8 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 275m2 stepped ML footprint 17.0m SW of point south of W. Grand Ave, north front as documented (odd address south side, road evidence); stepped outline converging with inset corner porches/service building. Score 23.0. East candidate rejected as neighbour. Anchor unverified, merged service building possible.
Anchor = footprint ring vertex-mean (-104.39868936, 32.83876731), never the NRHP point
(-104.39841224999998, 32.838853706000066).

## Model / stages / palette / heights

1. Massing: square artificial-stone block, hipped roof, inset NE/SE porch corners.
2. Openings/features: segmental-arch windows/doors, dormer windows.
3. Refinement: arcade piers/arch band front, fish-scale dormers, west chimney, quoin bands.

Heights eave 4.3 m / total 7.9 m: 1.5 stories + hip/dormers from Section 7/photo.
Gaps/inference: Service building excluded; arcade simplified to piers+band.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Inset NE/SE corner porches with round-arch arcades absent (piers only); stepped trace may merge service building

Stage-5 changes: inset NE/SE corner porches built as round-arch arcades: concrete-brick piers with impost blocks, dark arch openings, open-work rails and fish-scale shingle band above; segmental-arch windows widened; small side dormers added; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Inset corner arcades rebuilt as true recesses: piers flush with the facade, deep dark arch openings with open-work rails set between them, fish-scale band above; all other openings widened and shortened to segmental-arch proportions with concrete-brick lintel/sill bands; rear service strip split off as a lower muted addition so the square historic block reads before the merged trace. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002894 Atkeson, Willie D., House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002894-render.png`, 4 azimuths; stage-2 render `84002894-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Inset NE/SE corner porches with round-arch arcades absent (piers only); stepped trace may merge service building
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Square-plan 1.5-story hipped artificial-stone massing and tall west chimney are present, but the exceptional cast-concrete arcade, open-work rail, impost blocks, fish-scale shingles above arches and multiple dormers do not read; arched windows are narrow inventions versus segmental-arch openings.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: upturned eaves, dark pink mortar and rock-face/smooth block contrast absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: corner arcades now dark arched openings with piers/imposts and small side dormers added. Arcades still do not read as inset porches, windows remain tall round-arch rather than segmental, and the stepped trace may merge the service building.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Inset arcade porches and segmental windows still do not read; merged trace
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: corner arcades now dark recessed arches between flush piers, segmental openings with lintel/sill bands, dormers/chimney present; rear service strip still merged in trace.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Merged rear service trace; arcades still shallow
footprintProblem: merged
