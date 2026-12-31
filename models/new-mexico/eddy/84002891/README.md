---
nrhp_ref: '84002891'
name: Acord, John, House
state: new-mexico
county: eddy
city: Artesia
address: W. Main St.
gers_id: d52aede5-8c8d-40a3-a6ae-3d882f7ebbf1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.4063590125
lat: 32.8419134875
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002891
sculpt: sculpt.py
anchor:
  lon: -104.4063590125
  lat: 32.8419134875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000be9aa84a001a5ac0184ff344c66b4040edfe6783021a5ac0b846ba55c66b4040edfe6783021a5ac0c5984fb1c56b4040346612f5021a5ac08fe1b19fc56b4040f3bb9f09031a5ac0d310fa3ec16b404094748357011a5ac0cdddf824c16b404011f28b5c011a5ac067e43d18c26b4040411da045001a5ac09d9bdb29c26b4040be9aa84a001a5ac0184ff344c66b4040
  bbox:
  - -104.4064354
  - 32.8418318
  - -104.4062666
  - 32.8419902
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002891 — Acord, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

Nomination Text NOT digitized; Photos PDF viewed (looking southeast + south). John Acord House, Artificial Stone Houses of Artesia: 1.5-story rock-face artificial stone, cross-gable/hipped roof, large front dormer, porch across front slender columns, chimney, bay/side gable shingled, pergola/carport right in photo (later, not modelled as historic mass). Name in Overture Acord-Wheatley House.

Nomination availability: Text not digitized; Photos digitized/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `d52aede5-8c8d-40a3-a6ae-3d882f7ebbf1` v4, score 50.4, dist 5.9 m,
area 238.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 50.4 (>=34), 239m2 footprint named The Acord-Wheatley House 5.9m from point W. Main St — name convergence. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.4063590125, 32.8419134875), never the NRHP point
(-104.40640492999995, 32.84204903300002).

## Model / stages / palette / heights

1. Massing: artificial-stone house cross-gable roof, front dormer, porch mass.
2. Openings/features: front door/windows under porch, dormer window, side windows.
3. Refinement: porch columns/rail, chimney, belt band.

Heights eave 4.2 m / total 7.6 m: 1.5 stories + dormer from photos.
Gaps/inference: Text not digitized: details photo-only; pergola excluded.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Front porch rendered as a solid wall across the facade instead of open porch on slender columns; nomination text not digitized

Stage-5 changes: front porch opened (floor, slender columns, rail) instead of a solid wall across the facade; windows on core walls, dark sash; large front dormer and side bay. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Front dormer made dominant at photo scale (wider, taller, face brought forward over the porch roof, paired sash) and the competing cross-gable reduced so the dormer no longer reads small/muddled; side bay heightened with its own hipped cap and angled-side sash. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002891 Acord, John, House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002891-render.png`, 4 azimuths; stage-2 render `84002891-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/2.5/2.5/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Front porch rendered as a solid wall across the facade instead of open porch on slender columns; nomination text not digitized
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story artificial-stone house with large front dormer and cross/hip roof matches photo massing and name-matched footprint, but openings are pale slabs, dormer/gable articulation is muddled, and the defining open front porch is enclosed solid.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: rock-face block texture generic ashlar; pergola/carport correctly excluded as later. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos (text not digitized): front porch now open on slender columns with rail, dark sash on core walls. Large front dormer of the photo still reads small/muddled in the cross-hip roof and side bay is weak.
Re-judge scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Front dormer undersized/muddled vs photo
footprintProblem: none

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos (text not digitized): front dormer now dominant with paired sash over open columned porch, side bay heightened, but cross-hip roof still muddled and side openings sparse.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Muddled cross-hip roof and sparse side openings
footprintProblem: none
