---
nrhp_ref: '76001196'
name: First National Bank of Eddy
state: new-mexico
county: eddy
city: Carlsbad
address: 303 W. Fox St.
gers_id: 24c60abe-944d-408d-bc2a-7253f7e38580
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.2292273
lat: 32.418982299999996
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001196
sculpt: sculpt.py
anchor:
  lon: -104.2292273
  lat: 32.418982299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000060de2ddaad0e5ac02ff2576da3354040c5025fd1ad0e5ac04974e0e69e3540407a8ec877a90e5ac0262834ff9e354040146a9780a90e5ac00ca6ab85a335404060de2ddaad0e5ac02ff2576da3354040
  bbox:
  - -104.2293611
  - 32.4189118
  - -104.2290935
  - 32.4190528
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

# 76001196 — First National Bank of Eddy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (NE corner looking SW). First National Bank of Eddy 1890, 55x85ft two-story brick Fox/Canal corner, parapet concealing sloping metal roof, yellow-dark pink brick, cast-iron trim simulated stone, NE bank iron front plate glass Fox+Canal corner entry cast-iron columns low pediment sheet-metal string course, second windows semicircular arch single/pairs/triples continuous lintel sill course, NE corner stone 'First National Bank', sheet-metal cornice/parapet, large sheet-metal pyramid NE corner, NW triangular gable pediment.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `24c60abe-944d-408d-bc2a-7253f7e38580` v4, score 30.5, dist 9.5 m,
area 374.5 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 374m2 ML footprint 9.5m SE of point, 25.0x15.3m converging with documented 85x55ft (25.9x16.8m) at Fox/Canal SE corner; score 30.5, road evidence corner. Named Carlsbad National Bank 278m north rejected by distance/name. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.2292273, 32.418982299999996), never the NRHP point
(-104.22944533399999, 32.419094133000044).

## Model / stages / palette / heights

1. Massing: two-story brick corner block, parapet flat roof, NE pyramid.
2. Openings/features: plate-glass storefronts north/east, arched second windows grouped.
3. Refinement: string course, cornice/parapet band, corner pediments, cast-iron columns.

Heights eave 8.2 m / total 9.4 m: Two tall stories + parapet/pyramid from Section 7/photo; Overture height 6.9m low.
Gaps/inference: Lettering stone not modelled; west/south elevations inferred.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): NE corner iron front, corner entry with cast-iron columns/pediment and large sheet-metal pyramid are shrunk/absent

Stage-5 changes: NE corner iron front completed: larger plate glass, cast-iron columns returning around the corner, entablature and low pediment over the corner entry; sheet-metal pyramid enlarged; NW pediment gabled; corner name-stone panel; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Corner pyramid rebuilt in sheet-metal roof tone (not a pale trim cap), larger and taller on a brick parapet; the oversized dark roof plane inset and lowered behind the parapet; brick darkened toward the documented yellow-dark-pink and the 'First National Bank' corner stone enlarged on both street faces with dark lettering bars. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 76001196 First National Bank of Eddy (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`76001196-render.png`, 4 azimuths; stage-2 render `76001196-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: NE corner iron front, corner entry with cast-iron columns/pediment and large sheet-metal pyramid are shrunk/absent
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Two-story brick 55x85 ft block, parapet, string course and semicircular-arch upper windows in singles/pairs match documented size and photo rhythm, but ground-floor plate glass/iron front, NW triangular pediment, SE arched entry and 'First National Bank' stone do not read; windows are pale slabs.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: yellow-to-dark-pink brick variation, cast-iron trim simulating stone and sheet-metal cornice only banded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs NE-corner photo/Sec.7: plate-glass iron front, corner entry columns/pediment, enlarged sheet-metal pyramid and NW pediment now present with dark sash. Pyramid still sits as a pale cap on an oversized dark roof plane and brick/name-stone do not read at photo scale.
Re-judge scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Corner pyramid/roof plane and brick/name-stone still weak vs photo
footprintProblem: none

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs NE-corner photo/Sec.7: sheet-metal corner pyramid larger on brick parapet and roof inset, brick darkened, but long faces remain sparsely fenestrated vs photo arched bays and iron plate-glass front/name stone weak.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Sparse arched fenestration and weak iron front vs photo
footprintProblem: none
