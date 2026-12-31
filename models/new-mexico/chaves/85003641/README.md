---
nrhp_ref: '85003641'
name: Urton Orchards
state: new-mexico
county: chaves
city: Roswell
address: Rt. 3
gers_id: a1ab3ed2-35bf-4882-a7bf-869d84877e5b
overture_version: 4
status: finished
held_reason: null
lon: -104.48661166666666
lat: 33.43467316666666
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003641
sculpt: sculpt.py
anchor:
  lon: -104.48661166666666
  lat: 33.43467316666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000047e9d2bf241f5ac09f73b7eba5b740402fa704c4241f5ac0b7cf2a33a5b7404082e7dec3251f5ac0b7cf2a33a5b7404022dfa5d4251f5ac0b5e21b0a9fb74040e814e467231f5ac014eb54f99eb740402fdb4e5b231f5ac0cff753e3a5b7404047e9d2bf241f5ac09f73b7eba5b74040
  bbox:
  - -104.486684
  - 33.434539
  - -104.486533
  - 33.434751
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003641 — Urton Orchards

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (south/west elevations). Urton Orchards Queen Anne two-story red brick, turret SW corner, screened porch across main facade wrapping two sides, classical columns on pedestals spindled balustrade, gables four sides (east hipped) white plain shingles, polygonal tower from porch roof scalloped shingles, two tall brick chimneys east/west slopes, false third-floor window extended gable overhang columns/balustrade, 1/1 windows rough stone sills/lintels. Stone milk house east separate (not modelled).

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `a1ab3ed2-35bf-4882-a7bf-869d84877e5b` v4, score 39.2, dist 0.8 m,
area 303.2 m², sources Microsoft ML Buildings.
Score 39.2 (>=34), 303m2 ML footprint 0.8m from point; N-S long trace includes porch/rear. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.48661166666666, 33.43467316666666), never the NRHP point
(-104.48652737999998, 33.43457218800006).

## Model / stages / palette / heights

1. Massing: two-story red-brick block, cross-gable white-shingle roof, SW turret.
2. Openings/features: 1/1 windows both floors, porch door, turret windows, false third window.
3. Refinement: wrap porch columns/pedestals/rail, turret cone, two chimneys.

Heights eave 6.6 m / total 9.6 m: Two stories + cross gables/turret from Section 7/photo.
Gaps/inference: Screened porch shown open with columns; milk house excluded.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Windows render as pale detached slabs floating off brick walls; wrap porch floats

Stage-5 changes: all windows reattached to core/turret walls (pale detached slabs gone, dark 1/1 sash with stone trim); screened wrap porch completed on both sides with classical columns on pedestals and spindled balustrade; turret sash stacked. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85003641 Urton Orchards (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85003641-render.png`, 4 azimuths; stage-2 render `85003641-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/2.5/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Windows render as pale detached slabs floating off brick walls; wrap porch floats
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Two-story red-brick Queen Anne with SW turret, cross gables, white shingle roof and two chimneys is recognisable, but openings fail: 1/1 windows with rough stone sills/lintels, screened wrap porch on classical columns/pedestals, spindled balustrade and false third-floor window are absent or floating.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: scalloped turret shingles, east hipped gable and milk house (correctly excluded) — fix window/porch attachment first. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: all windows reattached to core/turret walls with dark 1/1 sash, screened wrap porch completed on both sides with classical columns on pedestals and spindled balustrade, turret sash stacked. False third-floor window still weak and trace merges porch/rear.
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: False third-floor window weak; merged porch/rear trace
footprintProblem: merged
