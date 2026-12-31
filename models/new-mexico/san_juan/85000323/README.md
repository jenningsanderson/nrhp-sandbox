---
nrhp_ref: '85000323'
name: American Hotel
state: new-mexico
county: san_juan
city: Aztec
address: 300 S. Main
gers_id: 0611a431-97ed-4f38-b1ce-0d735012d5cc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.9989406875
lat: 36.8186798375
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000323
sculpt: sculpt.py
anchor:
  lon: -107.9989406875
  lat: 36.8186798375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000086048c2eefff5ac074e3271fcc68424020538891efff5ac0c286a757ca6842406878b306efff5ac045ad7a0aca684240f7bcd17defff5ac00b3fdde5c7684240c22275f1edff5ac0236d3e09c7684240048b68e0ecff5ac07aba04f1cb6842400385306deeff5ac0f64b7acecc684240cd29b7a3eeff5ac0f709fbd1cb68424086048c2eefff5ac074e3271fcc684240
  bbox:
  - -107.9989971
  - 36.8185741
  - -107.9988328
  - 36.8187502
publishable: false
footprint_problem: split
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000323 — American Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (3/4 view). 1906-07 two-story Decorative Brick hotel, 300 S. Main, Flemish/common bond, stone foundation, projecting buff brick sills, splayed segmental arches red mortar, zipper/dentil cornice with corbeled pilasters, single door with transom, reconstructed front porch lathe-turned rail/columns, bricked-in second-story windows reopened 1981, shorter first-floor windows. Photo: long ~7-bay upper facade, flat parapet roof, porch across front.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `0611a431-97ed-4f38-b1ce-0d735012d5cc` v2, score 19.7, dist 20.3 m,
area 182.6 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED by size/fragmentation: top candidate b77926b7 (94m2, 18.0x5.0m strip, score 35.6) is a front fragment too shallow for the two-story hotel; f38c9d97 (86m2) too small. Chosen 0611a431 (183m2, 18.5x13.2m, 20.3m, score 19.7) east of Main St matching long hotel block across from Aztec Motor Co. (301 S. Main); road evidence Main St east side. Fragmented footprint, anchor unverified.
Anchor = footprint ring vertex-mean (-107.9989406875, 36.8186798375), never the NRHP point
(-107.99920019099994, 36.818663678000064).

## Model / stages / palette / heights

1. Massing: two-story brick block 18m long on Main St axis, flat parapet roof.
2. Openings/features: seven upper segmental-arch bays, shorter lower windows, single transom door.
3. Refinement: front porch deck/columns/rail, dentil cornice band, buff sill band, pilaster strips.

Heights eave 7.4 m / total 8.1 m: Two stories + parapet from Section 7 and photo proportion.
Gaps/inference: Porch depth/bay count from single 3/4 photo; rear elevation follows front rhythm.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Reassigned fragmented footprint (chosen 183 m2 trace 20.3 m from point, top candidates were front fragments); identity/anchor unverified

Stage-5 changes: upper balcony with rail and posts over the ground porch per photo (was a single awning); wider shallower segmental arches; flat roof behind brick parapet; dentil brackets and readable corbeled pilasters; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'split' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Segmental arches widened and shallowed on both floors; flat roof inset behind a full brick parapet so it no longer reads as a dark slab; corbeled pilasters refinished in buff trim, stone foundation and buff sill courses added, and a sign band over the porch strengthens the hotel identity on the fragmented trace. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85000323 American Hotel (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85000323-render.png`, 4 azimuths; stage-2 render `85000323-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 4/3.5/3/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Reassigned fragmented footprint (chosen 183 m2 trace 20.3 m from point, top candidates were front fragments); identity/anchor unverified
footprintProblem: split

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Long two-story brick block, seven arched upper bays and flat parapet match the photo, but the photo's upper balcony over a ground porch is rendered as a single awning porch, arches are too pointed, and side/rear elevations are sparse invented rhythm. Dentil/zipper cornice and corbeled pilasters do not read.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: buff sills, segmental (not pointed) arches, lathe-turned rail/columns and transom door need work; parapet reads as a thick dark slab. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: upper balcony with rail/posts over ground porch, wider segmental arches, dentil brackets and corbeled pilasters now present. Arches still pointed/narrow, roof reads as dark slab, and reassigned fragmented footprint/anchor remain unverified.
Re-judge scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Fragmented reassigned footprint; identity/anchor unverified
footprintProblem: split

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: two-story brick hotel, parapet with inset roof, wider segmental arches, balcony/porch and sign band on front; fragmented reassigned footprint/anchor still unverified.
Re-judge scores: 4/3.5/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Fragmented reassigned footprint; identity unverified
footprintProblem: split
