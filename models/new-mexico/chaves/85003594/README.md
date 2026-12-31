---
nrhp_ref: '85003594'
name: Goddard, Robert H., House
state: new-mexico
county: chaves
city: Roswell
address: Rt 3 E. on Mescalero Rd.
gers_id: c08c2b41-fbab-4074-90d9-d8432f3f1d46
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.5022920875
lat: 33.4315421875
eave_height_m: 3.9
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003594
sculpt: sculpt.py
anchor:
  lon: -104.5022920875
  lat: 33.4315421875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008d614ed026205ac046c1429c3db740407b0d66b826205ac0b3b7efac38b7404005e33b8c24205ac00de94bca38b74040b817e2a224205ac0a5c97b8b3db74040c5b4caa722205ac040bc53a63db74040cbd0c2af22205ac0aa2457563fb74040b090b93228205ac0ec89ae0b3fb740403f34982b28205ac0100aa58a3db740408d614ed026205ac046c1429c3db74040
  bbox:
  - -104.5024535
  - 33.4314171
  - -104.5021152
  - 33.4316204
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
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

# 85003594 — Goddard, Robert H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking north). Robert H. Goddard House, one-story flat-roof adobe Pueblo Revival, stucco painted gray, irregular plan around inner courtyard, portal porch west side stone floor, garage converted living space circular window, parapet vigas (two either side, added section higher), four fireplaces. Photo: low gray stucco, flat parapet, vigas, circular window left, portal.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `c08c2b41-fbab-4074-90d9-d8432f3f1d46` v1, score 54.5, dist 1.4 m,
area 369.1 m², sources OpenStreetMap.
Score 54.5, 369m2 footprint named Robert H. Goddard House 1.4m from point — name convergence. Courtyard plan merged in trace; model perimeter block, courtyard as roof inset massing note. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.5022920875, 33.4315421875), never the NRHP point
(-104.50246576599994, 33.43157043900004).

## Model / stages / palette / heights

1. Massing: one-story adobe/stucco perimeter block, flat parapet roof.
2. Openings/features: portal entry west, casement windows, circular window.
3. Refinement: viga ends, parapet band, portal posts, chimneys.

Heights eave 3.9 m / total 4.5 m: One story flat parapet from Section 7/photo.
Gaps/inference: Inner courtyard not cut out (solid massing); room-by-room plan not modelled.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Inner courtyard filled in as solid block (brown roof inset is not a courtyard); west portal porch absent

Stage-5 changes: inner courtyard modelled as a real open void ringed by four wings at stepped parapet heights (was a solid block with a brown inset); west portal with stone floor and stout posts; circular window at full scale; larger dark-sash windows incl. courtyard faces; projecting vigas. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Courtyard plan made irregular (offset court, varied wing heights, stepped parapet blocks, projecting front room) and roof planes demoted: gray stucco parapet caps at wing height replacing the dark roof slabs, so the elevations read as parapets with vigas. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85003594 Goddard, Robert H., House (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85003594-render.png`, 4 azimuths; stage-2 render `85003594-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 2.5/2.5/2.5/4/3 = 2.90
Verdict: HELD
Largest discrepancy: Inner courtyard filled in as solid block (brown roof inset is not a courtyard); west portal porch absent
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Gray stucco one-story flat-parapet Pueblo Revival colour/material is right and footprint is name-matched, but the irregular courtyard plan, portal with stone floor, circular garage-conversion window scale and projecting vigas do not read; windows are tiny slots in a warehouse slab.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: viga ends are dots, parapet addition/viga height change and four fireplaces not modelled. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: inner courtyard now a real open void ringed by stepped-parapet wings, west portal, circular window and projecting vigas present. Plan is overly regular/rectangular and roof planes read as dark slabs vs gray stucco parapets.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Overly regular courtyard plan and dark roof slabs
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: irregular courtyard plan, gray stucco parapet caps at wing height, portal and stepped parapets; vigas/circular window weak and merged trace remains.
Re-judge scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Weak vigas/circular window; merged trace
footprintProblem: merged
