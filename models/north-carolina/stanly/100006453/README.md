---
nrhp_ref: '100006453'
name: Hall, Julius Clegg, House and Grounds
state: north-carolina
county: stanly
city: Albemarle
address: 343 North Second St.
gers_id: 19660b01-84a3-4ada-acc3-1a12f7cce32f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.19810043
lat: 35.35560248
eave_height_m: 6.9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006453
  substitute_evidence: https://files.nc.gov/ncdcr/historic-preservation-office/NRAC-Agenda/ST1_Hall-House-National-Register-Nomination.pdf
sculpt: sculpt.py
anchor:
  lon: -80.19810043
  lat: 35.35560248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000012fccadead0c54c0765bd88981ad4140e3214212ac0c54c0886aa56b81ad4140431372efab0c54c038a1100187ad4140ee36b929af0c54c0d9c6e93587ad4140c4ce143aaf0c54c0a4d3049b84ad4140488556ccad0c54c05ddf878384ad414012fccadead0c54c0765bd88981ad4140
  bbox:
  - -80.198195
  - 35.3555121
  - -80.1979941
  - 35.3556888
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: 2aa873d4-d181-4d50-8e59-d6653f62d4ce F3
  rejudge_agent: 952da55d-1dbf-4f6c-9efd-e81fda5cf3af RJ3 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006453 — Hall, Julius Clegg, House and Grounds

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: judge stage-4 scores 3/3/3/3.5/3.5 = 3.20, HELD (see JUDGE.md); stage-5 fix below, awaiting re-judge.

## Evidence

1912-13 Colonial Revival brick house facing east: symmetrical three-bay two-story-with-attic main block, classically detailed entrance porch, modillion-block cornice, one-story south sun porch/parlor and one-story-with-attic rear ell (modelled as west ell mass; south porch not separately resolved in footprint). NPS PDFs are 1965-byte placeholders (not digitized); NC HPO nomination summary extract read, no photo viewed; dormers/chimneys inferred.
Substitute evidence cited: https://files.nc.gov/ncdcr/historic-preservation-office/NRAC-Agenda/ST1_Hall-House-National-Register-Nomination.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `19660b01-84a3-4ada-acc3-1a12f7cce32f` v4, score 90.0, dist 0.0 m,
area 258.8 m², sources Microsoft ML Buildings.
Score 90.0 point-in-footprint, 258.8m2, margin 71.7 over neighbour.
Anchor = footprint ring vertex-mean (-80.19810043, 35.35560248), never the NRHP point [-80.19808599999999, 35.355585000000076].
Identity: confident match.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-3, 9.4, -8.5, 9.2, 6.9, 'hip', 9.6), (-8.4, -3, -6, 6, 3.6, 'gable_u', 5.6)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.
5. Fix round (stage-5, addressing the judge's largest discrepancy): documented one-story south sun porch/parlor added as a glazed projection (wide south glazing, west-end window, shed roof) within the original plan extent, upper south windows moved to the main wall above its roof; centre ground window overlapping the centre door removed; north ground row and rear-ell side windows added; chimneys changed from pale accent to brick; city spelling corrected to Albemarle.

Palette wall [0.58, 0.34, 0.27, 1], roof [0.32, 0.32, 0.34, 1], accent [0.9, 0.88, 0.82, 1], texture brick.
Heights eave 6.9 m / total 10.2 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 100006453 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Documented one-story south sun porch/parlor is absent and the rear ell is a plain 1-story gabled block, so the Colonial Revival composition reads as main block + shed-like ell; hip roof, dormers and paired chimneys are inferred with no photo viewed (NPS PDFs 1965-byte placeholders, NC HPO summary only).
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Front 3-bay x 2-story rhythm and modillion band are right in principle, but the centre ground window and centre door occupy the same bay (overlap), the north elevation has upper windows only, and ell windows are token. Brick/white trim plausible; roof colour and chimney material (pale accent, not brick) unverified. Rects sum ~284 m2 vs 258.8 m2 footprint (~10% over).

## Regression / detail check
Windows are regular (no irregular-overlap regression beyond the door/centre-window collision); silhouette dormers/chimneys are invented detail, not evidence — remove or verify against the NC nomination photos before any pass.

## Re-judge RJ3 (stage-5, independent — not the sculptor/fixer)
Final scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Hip roof, attic dormers and paired chimneys remain inferred with no photo viewed, and in render the dormers read as small broken triangles poking through the hip slope rather than formed dormers.
footprintProblem: none
Critique: Stage-5 fix verified: documented one-story south sun porch/parlor added as glazed projection with shed roof, centre ground window/door collision removed, north ground row and rear-ell side windows added, chimneys now brick. Front 3-bay rhythm and modillion band read correctly. Entrance porch is still a flat slab on thin columns, rects sum ~281 m2 vs 258.8 m2 footprint (~8% over) and the entrance porch projects beyond the footprint.
Regression/detail check: No window-regularity regression vs stage-3 and no new invented complexity beyond the documented sun porch; silhouette dormers/chimneys are unverified detail and the dormer geometry is defective in render — verify/remove against nomination photos. Below pass bar on mean.
