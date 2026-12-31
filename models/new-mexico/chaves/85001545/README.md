---
nrhp_ref: '85001545'
name: Saunders-Crosby House
state: new-mexico
county: chaves
city: Roswell
address: 200 E. Deming
gers_id: 565958aa-9585-4623-abd5-659a277e62a1
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.52063687142856
lat: 33.385368500000006
eave_height_m: 6.4
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001545
sculpt: sculpt.py
anchor:
  lon: -104.52063687142856
  lat: 33.385368500000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000053701d8851215ac0e8b68ebb52b14040ef2076a650215ac0f963ffe153b14040066344a250215ac02794748357b1404034c467a153215ac08ccfae8c57b140401161b2a753215ac0a038db3752b140404760072953215ac0faf9a53451b14040474f368a51215ac0e8bcc62e51b1404053701d8851215ac0e8b68ebb52b14040
  bbox:
  - -104.5207309
  - 33.38529
  - -104.5205465
  - 33.3854843
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001545 — Saunders-Crosby House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking east). Saunders-Crosby House 1905 Queen Anne, wood frame weatherboard, centre two-story hexagonal cupola/tower + matching hexagonal porch cupola with weathervane, gingerbread eaves, gable fans, large pilastered porch west wrapping north+east, front triple windows continuous sill, leaded/stained glass, precast stone porch pillars, lattice trellis, four brick chimneys one through cupola. Photo: white house, central hexagonal tower conical roof, wrap porch, gables.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `565958aa-9585-4623-abd5-659a277e62a1` v2, score 25.0, dist 69.9 m,
area 321.1 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED by exact name: nearest e3346d0d (105m2, 9.5m, score 30.5) rejected as too small/unnamed neighbour; chosen 565958aa named 'Saunders-Crosby House' (321m2, 69.9m, name-sim 1.00, score 25.0) south of Deming St as nomination bounds property north by Deming — NRHP point offset north to street. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.52063687142856, 33.385368500000006), never the NRHP point
(-104.52057233899995, 33.38618279000008).

## Model / stages / palette / heights

1. Massing: two-story weatherboard block, hip/gable roof, central hexagonal tower.
2. Openings/features: triple front windows, wrap porch openings, tower windows.
3. Refinement: hexagonal porch cupola + weathervane, porch pillars/rail, chimneys, gingerbread band.

Heights eave 6.4 m / total 13.1 m: Two stories + hexagonal cupola from Section 7/photo.
Gaps/inference: Porch wrap simplified; stained glass not modelled.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Detached/floating windows off the wall plane and wrap porch rendered as solid slab; exact-name trace is 69.9 m from NRHP point

Stage-5 changes: wrap porch opened on three sides with precast pillars, side decks/roofs and lattice rails (was a solid slab); all windows reattached to core walls (none floating); front triple windows with continuous sill; hexagonal cupola and porch cupola raised to photo scale with weathervane; four chimneys; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'offset' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Central hexagonal cupola rebuilt as the tall tower of the photo: narrower shaft raised well clear of the hip roof, taller conical cap (total 13.1 to 14.6 m), two tiers of tower sash and a weathervane; the smaller porch cupola now contrasts as the matching secondary element. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85001545 Saunders-Crosby House (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85001545-render.png`, 4 azimuths; stage-2 render `85001545-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/2/3/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Detached/floating windows off the wall plane and wrap porch rendered as solid slab; exact-name trace is 69.9 m from NRHP point
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Central hexagonal cupola and porch cupola are present but squat; the Queen Anne identity fails in openings: front triple windows with continuous sill, leaded/stained glass, gingerbread eaves, gable fans, precast porch pillars and lattice trellis are absent, and several windows float in air.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: weathervane, four chimneys (one through cupola) and hexagonal porch repeat only hinted; this needs a fix round, not material polish. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: wrap porch opened on three sides with pillars/lattice rails, all windows reattached to core walls, front triple windows and raised hexagonal cupolas with weathervane. Central cupola still squat vs the tall hexagonal tower and exact-name trace is offset from the NRHP point.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Central cupola squat vs tall hexagonal tower; offset trace
footprintProblem: offset

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: central hexagonal tower now tall with conical cap/weathervane, smaller porch cupola and wrap porch; body is boxy hip-roofed vs photo gables and windows sparse; offset trace.
Re-judge scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Boxy hip body and sparse windows vs photo; offset trace
footprintProblem: offset
