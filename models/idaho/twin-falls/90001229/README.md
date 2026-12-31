---
nrhp_ref: '90001229'
name: Kimberly High School
state: idaho
county: twin-falls
city: Kimberly
address: 141 Center St. W.
gers_id: f3903e07-4093-4f55-8963-0d4d08af1807
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3661577
lat: 42.533214
eave_height_m: 8.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001229
sculpt: sculpt.py
anchor:
  lon: -114.3661577
  lat: 42.533214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d11f9a7972975cc05a2db0c744444540a29bfd8172975cc0f54a598638444540aa0eb9196e975cc025cff57d38444540aa0eb9196e975cc0658a39083a4445409fc893a46b975cc0950ed6ff39444540b70a62a06b975cc0e9b985ae44444540c82764e76d975cc0e9b985ae44444540c82764e76d975cc0952bbccb454445404f5b238271975cc065a71fd4454445404f5b238271975cc089b14cbf44444540d11f9a7972975cc05a2db0c744444540
  bbox:
  - -114.366364
  - 42.532974
  - -114.365944
  - 42.533381
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001229 — Kimberly High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 two-story reddish-brown brick high school, T plan: E-W classroom block north, one-story auditorium ell south; flat roof stepped parapet north, seven north bays (blank outer bays with masonry rectangles/letter K, entrances bays 2+6 with concrete arches, centre three bays 1/1 sash both floors continuous concrete sills), east/west ends repeat pattern, ell large windows E/W, south single+triple sets, thunderbird raised brick south. Photos north/NE/SE.

## Match decision

score 90 point-in-footprint, 1417m2 outline includes later south additions; historic T inset (2-story north block + centre ell).
Candidate f3903e07-4093-4f55-8963-0d4d08af1807 v3 score 90.0, dist 0.0m, area 1417.2m2, height 5.409760475158691, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-114.3661577, 42.533214), never the NRHP point [-114.36605722099995, 42.53320320200004].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 8.4 m / total 11.0 m from nomination stories/dimensions and photo proportion.
Wall [0.5, 0.3, 0.22, 1], roof [0.32, 0.29, 0.27, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Later campus buildings in outline not modelled; letter K not modelled. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Auditorium ell centred on the classroom block restoring the T plan, later-addition extent excluded; entrances moved to bays 2 and 6 with concrete arches/pendants and double 2/2 sets above, blank outer bays with raised masonry rectangles; stepped north parapet with coping and year panels; plain 1/1 centre sash with continuous concrete sills/lintel and bracketed shade roof; raised-brick thunderbird motif on ell south wall; boarded basement windows; flat roofs inset inside parapets. Outline remains footprintProblem too-big.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 90001229 — Kimberly High School — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/3.0/2.5/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: Auditorium ell is off-centre so the documented T plan does not read, and the stepped north parapet is absent.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Two-story reddish-brown block plus one-story south ell, centre three bays both floors, entrances and ell single/triple windows are present, but later additions make the outline oversize (FP capped) and the ell attaches toward one end rather than centring the T. North entrances sit in the outer bays instead of bays 2 and 6 with blank masonry/K outer bays, concrete arches/pendants and stepped parapet/coping are missing, centre sash are grouped grids, south thunderbird raised brick is absent, and basement/boarded windows are not shown.

## Fix instructions (next round)

- Centre the ell on the classroom block to restore the T; keep later-addition extent out of the historic massing.
- Move entrances to bays 2/6, restore blank outer bays with masonry rectangles, concrete arches and stepped parapet.
- Plain 1/1 centre sash with continuous sills; add thunderbird brickwork on ell south wall.

Final scores: 3.5/3.5/3/3/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Stepped north parapet and south thunderbird brickwork barely read and brick is too dark; later-addition outline caps footprint fit.
footprintProblem: too-big
