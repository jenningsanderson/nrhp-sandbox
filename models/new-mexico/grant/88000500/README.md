---
nrhp_ref: '88000500'
name: Andazola, Trinidad, House
state: new-mexico
county: grant
city: Dwyer
address: SE of NM 61 and S of Eby Ranch Rd.
gers_id: 124a0ee9-7778-4dba-8013-d4072df8ac19
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.87653526
lat: 32.62020236
eave_height_m: 3.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000500
sculpt: sculpt.py
anchor:
  lon: -107.87653526
  lat: 32.62020236
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000c89c5b917f85ac05c3ae63c634f404094ae4fef18f85ac00e4faf94654f4040f8e0b54b1bf85ac01b09d91e624f404070bb2b161af85ac06af40fc75f4f40400c89c5b917f85ac05c3ae63c634f4040
  bbox:
  - -107.876666
  - 32.6201104
  - -107.8764481
  - 32.6202875
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000500 — Andazola, Trinidad, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1893 stuccoed adobe Hispanic vernacular: single-file section side-facing gables, gabled rear addition, Anglo shed-roofed front porch, asphalt shingle gables, 2/2 double-hung + wood casements, stuccoed exterior chimney. Photo 68 (N/W sides) viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `124a0ee9-7778-4dba-8013-d4072df8ac19` v4, score 33.4, dist 6.6 m,
area 184.8 m², sources Microsoft ML Buildings, Overture name None.
Nearest 6.6m score 33.4 assumptive (just under 34); clear nearest by 40m margin, 185m2 fits house+addition.
Anchor = footprint ring vertex-mean (-107.87653526, 32.62020236), never the NRHP point
(-107.87645422099996, 32.62031378700004).
Footprint problem: assumptive match.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×9 m main block on footprint axes
   (u at 90°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 5 front bays, 2 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.3 m / total 5.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Roof planes separated: main ridge lowered, rear gabled addition narrower/lower, front porch changed to sloped shed roof; front 2/2 windows enlarged/cleared of door.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Main roof pitch shallowed, porch roof dropped clear of eave with shadow gap/fascia, chimney reduced, openings enlarged/denser on sides.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
