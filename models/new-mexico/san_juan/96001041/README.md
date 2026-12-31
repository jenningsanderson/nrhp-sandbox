---
nrhp_ref: '96001041'
name: Aztec Ruins Administration Building--Museum
state: new-mexico
county: san_juan
city: Aztec
address: Approximately .75 mi. N of US 550, on outskirts of Aztec, Aztec Ruins National
  Monument
gers_id: 1a4ebc82-7aa0-471a-b513-742cfabe96e4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.00028964210526
lat: 36.83457132631579
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001041
sculpt: sculpt.py
anchor:
  lon: -108.00028964210526
  lat: 36.83457132631579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000009d66817607005bc0a6de09acd26a4240c7e52e7807005bc0e91b87b0d06a4240b5f3a21b06005bc0951d2cadd06a4240eb93371b06005bc018b49080d16a42404510e7e104005bc0c4b5357dd16a4240c231cb9e04005bc030f65e7cd16a4240331bbf4b04005bc09b36887bd16a4240ab0fda6102005bc01eb97f76d16a4240766f456202005bc05f1ed72bd16a4240b8c3cb7800005bc0e2a0ce26d16a4240d0059a7400005bc0e004f060d56a424006a62e7400005bc0459c4eb2d56a42400a12dbdd03005bc01618b2bad56a424027254e3805005bc069160dbed56a42409265773705005bc051ba9976d66a42407976f9d607005bc0f7b64f7dd66a4240a3f5a6d807005bc04055e0bfd46a4240dffc868906005bc0ec5685bcd46a4240d3db9f8b06005bc0e89f85a9d26a42409d66817607005bc0a6de09acd26a4240
  bbox:
  - -108.0004789
  - 36.8344933
  - -108.0000277
  - 36.8346707
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001041 — Aztec Ruins Administration Building--Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (south elevation 1958 museum addition). Aztec Ruins Administration Building-Museum: stone nucleus residence/display room 1919-25 stuccoed 1934, flat roof parapet, south portale on inverted juniper posts low stone wall, T-shaped entries ribbon lights, paired 6-light casements, 1934-35 lobby, 1958 concrete-block museum SE + restroom/library wings, later collections/access additions. Complex modelled as matched building only.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `1a4ebc82-7aa0-471a-b513-742cfabe96e4` v1, score 43.5, dist 9.7 m,
area 605.1 m², sources OpenStreetMap.
Score 43.5 (>=34), 605m2 footprint named Aztec Ruins Visitor Center 9.7m from point — same building in current use; name convergence. West Great House candidate rejected by name. Anchor unverified, complex additions merged in trace.
Anchor = footprint ring vertex-mean (-108.00028964210526, 36.83457132631579), never the NRHP point
(-108.00009556899994, 36.83441083800005).

## Model / stages / palette / heights

1. Massing: long one-story stucco block flat parapet roof, SE museum wing lower.
2. Openings/features: south entries with ribbon lights, paired casements, small square windows.
3. Refinement: south portale posts/low wall, viga ends band, parapet band.

Heights eave 4.2 m / total 4.9 m: One story flat-roof Pueblo Revival from Section 7/photos.
Gaps/inference: Phased additions simplified to main block + wing; interior courtyard not modelled.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Phased complex (1919-25 nucleus, 1934 lobby, 1958 museum/wings, later additions) flattened to one long low slab on a merged 605 m2 trace

Stage-5 changes: phased complex articulated as nucleus/lobby/museum/wing blocks at stepped heights and setbacks (was one long low slab); south portale on stout juniper posts with low stone wall; larger paired casements, ribbon lights, viga ends and green stone band; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Phased complex de-slabbed: 1919-25 nucleus raised with stone base band and parapet cap, lobby recessed, 1958 museum and wing lowered and muted with inset roof planes behind stucco parapets instead of brown slabs, portale posts thickened and stepped parapet blocks added. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 96001041 Aztec Ruins Administration Building--Museum (san_juan, New Mexico)

Judge did not sculpt this model. Compared candidate render (`96001041-render.png`, 4 azimuths; stage-2 render `96001041-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 2.5/2.5/2.5/3.5/3 = 2.80
Verdict: HELD
Largest discrepancy: Phased complex (1919-25 nucleus, 1934 lobby, 1958 museum/wings, later additions) flattened to one long low slab on a merged 605 m2 trace
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Stucco flat-parapet massing and name-matched footprint are right in outline, but proportions are too long/low, windows are tiny, and the south portale on juniper posts, viga ends, T-shaped entries and ribbon lights do not read. Courtyard/addition articulation lost.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: crenelated-parapet history, green stone band, paired 6-light casements and low stone portale wall absent. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: phased complex articulated as stepped nucleus/lobby/museum/wing blocks, south portale on juniper posts, larger paired casements/ribbon lights/viga ends. Complex still reads as a long low slab with brown roof planes on the merged trace.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Long low slab proportions on merged complex trace
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: stepped nucleus/lobby/museum blocks, portale on posts and stucco parapets with inset roofs; roof planes still pyramidal slabs, windows sparse, merged complex trace.
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Pyramidal roof slabs and sparse windows; merged trace
footprintProblem: merged
