---
nrhp_ref: '84002930'
name: Mauldin-Hall House
state: new-mexico
county: eddy
city: Artesia
address: 501 S. Roselawn Ave.
gers_id: 316384b2-db31-45f6-b7ad-05a102fa89d8
overture_version: 4
status: finished
held_reason: null
lon: -104.399423325
lat: 32.837618025
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002930
sculpt: sculpt.py
anchor:
  lon: -104.399423325
  lat: 32.837618025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bc6367c08f195ac0f1e14856346b4040cea046c68f195ac09d819197356b4040f234aa1d8f195ac06dfdf49f356b404081ef91288f195ac066063b0f386b4040f8640ffe8f195ac0d74b5304386b4040871ff70890195ac0711e4e603a6b4040cd2445bf91195ac053a97e4a3a6b40409e7296a391195ac0152ef53d346b4040bc6367c08f195ac0f1e14856346b4040
  bbox:
  - -104.3995207
  - 32.8375318
  - -104.3993601
  - 32.837719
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

# 84002930 — Mauldin-Hall House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking east). Mauldin-Hall 1.5-story cross-gabled Queen Anne artificial stone L-shaped, porch wooden Doric columns curves north side/NW corner, asbestos gable roof fish-scale gable ends two patterns oval bull's-eye windows high gables, flared eaves two brick chimneys dormers east/west, segmental-arch windows smooth lintels/sills, painted yellow white trim, east lean-to.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `316384b2-db31-45f6-b7ad-05a102fa89d8` v4, score 34.1, dist 5.9 m,
area 240.0 m², sources Microsoft ML Buildings.
Score 34.1 (>=34), 240m2 ML footprint 5.9m SE of point east side S. Roselawn odd address front west (photo looking east, road evidence). Anchor unverified.
Anchor = footprint ring vertex-mean (-104.399423325, 32.837618025), never the NRHP point
(-104.39948803499999, 32.83777640200003).

## Model / stages / palette / heights

1. Massing: L-shaped stone house cross gables, north/W porch mass.
2. Openings/features: segmental-arch windows, oval gable windows, entry.
3. Refinement: curved porch columns/rail, dormers, two chimneys, flare band.

Heights eave 4.4 m / total 8.2 m: 1.5 stories cross-gable from Section 7/photo.
Gaps/inference: Porch curve simplified to L porch; rear cottage excluded.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Curved north/NW porch absent; east/west dormers absent

Stage-5 changes: curved north/NW porch built with curved floor/roof prisms, Doric columns following the curve and segmented rails (was a solid slab); east and west dormers added; fish-scale gable ends; windows on core walls, dark segmental-arch sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

All side/front openings widened and shortened to segmental-arch proportions with smooth lintel/sill courses; both brick chimneys moved onto the main ridge line and grounded through the roof so neither reads detached; bull's-eye windows added to the side gables. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 84002930 Mauldin-Hall House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002930-render.png`, 4 azimuths; stage-2 render `84002930-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Curved north/NW porch absent; east/west dormers absent
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story cross-gabled L-shaped artificial-stone Queen Anne, yellow paint and oval bull's-eye gable windows match photo/Section 7 in outline, but porch on Doric columns, fish-scale gable ends in two patterns, flared eaves, two chimneys and segmental-arch windows are weak/pale.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: white trim and east lean-to hinted only; rear cottage excluded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: curved north/NW porch with columns following the curve, east/west dormers, fish-scale gables and bull's-eye now present. Side windows remain tall arched rather than segmental and a chimney reads detached in some azimuths.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Tall arched side windows vs segmental-arch openings
footprintProblem: none

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: cross-gabled yellow-painted block, curved columned porch, segmental openings with lintel/sill courses, bull's-eye gables, dormers and both chimneys grounded on ridge; fish-scale gable pattern weak.
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Fish-scale gable pattern weak vs Sec.7
footprintProblem: none
