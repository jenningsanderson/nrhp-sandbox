---
nrhp_ref: '84002898'
name: Baskin, William, House
state: new-mexico
county: eddy
city: Artesia
address: 811 W. Quay Ave.
gers_id: b42e6f81-b484-4516-8d64-6a6ef80eefab
overture_version: 4
status: finished
held_reason: null
lon: -104.40703205
lat: 32.84083916666667
eave_height_m: 6.7
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002898.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002898.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002898
sculpt: sculpt.py
anchor:
  lon: -104.40703205
  lat: 32.84083916666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ab5ad2510e1a5ac038dbdc989e6b404006f4c29d0b1a5ac0206bfc789e6b40400cf9b1930b1a5ac0c042e6caa06b404035bade910c1a5ac0e3bca4d6a06b4040c45dbd8a0c1a5ac042edb776a26b40400b630b410e1a5ac036e3d98aa26b4040ab5ad2510e1a5ac038dbdc989e6b4040
  bbox:
  - -104.407124
  - 32.8407737
  - -104.4069566
  - 32.8408979
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002898 — Baskin, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (rear + looking south). William Baskin House square two-story hipped artificial stone hipped-box, Doric porch across first facade wooden columns denticulated entablature, asymmetrical fenestration offset double-hung single-pane, rock-face blocks, smooth lintels/sills, rear service building + lean-to excluded, asbestos shingle roof, painted blue.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `b42e6f81-b484-4516-8d64-6a6ef80eefab` v4, score 32.7, dist 7.3 m,
area 172.4 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 172m2 ML footprint 7.3m south of point, south side W. Quay Ave odd address front north (road evidence); score 32.7. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.40703205, 32.84083916666667), never the NRHP point
(-104.40705325199997, 32.84096963800005).

## Model / stages / palette / heights

1. Massing: square two-story artificial-stone box, hipped roof, front porch.
2. Openings/features: asymmetrical offset windows both floors, front door.
3. Refinement: Doric porch columns/entablature, lintel band, chimney.

Heights eave 6.7 m / total 9.0 m: Two stories + hip from Section 7/photo.
Gaps/inference: Service building/lean-to excluded; blue paint from nomination.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Doric porch across facade absent — only an entablature strip floats on the wall

Stage-5 changes: Doric porch across the facade opened: floor, stouter wooden columns supporting the denticulated entablature, rail (was a solid wall with a floating entablature strip); dark sash instead of pale slabs. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 84002898 Baskin, William, House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002898-render.png`, 4 azimuths; stage-2 render `84002898-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/2.5/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Doric porch across facade absent — only an entablature strip floats on the wall
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Square two-story hipped-box artificial-stone massing and documented blue paint are correct, but wooden Doric columns, denticulated entablature support, asymmetrical/offset fenestration and smooth lintels/sills do not read; windows are pale slabs.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: rock-face mould texture generic; rear service building/lean-to correctly excluded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: Doric porch across facade now open with wooden columns supporting the entablature, rail and dark sash; blue-grey artificial-stone palette retained. Plan reads more rectangular than the square photo massing but within footprint tolerance.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Rectangular plan vs square hipped-box photo massing
footprintProblem: none
