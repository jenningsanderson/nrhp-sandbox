---
nrhp_ref: '88000514'
name: Eby, Tom, Storage Building
state: new-mexico
county: grant
city: Dwyer
address: W of NM 61 and N of Eby Ranch Rd.
gers_id: 315c1bee-2ee6-460f-94ed-f19af5adb5ec
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -107.86720094
lat: 32.62872982
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000514
sculpt: sculpt.py
anchor:
  lon: -107.86720094
  lat: 32.62872982
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000041a43a7881f75ac06c54f190735040402b29c12c7ef75ac0ce35ccd078504040838593347ff75ac0624b8fa67a5040409008d7ed7df75ac06d077eaf7c5040403c7da9447ef75ac067bad7497d50404066440eb67df75ac060c9552c7e504040bf72ce997ef75ac0c5fe57c27f504040aca2e47a80f75ac0f6bc76c47c504040b2310add80f75ac0e465f2727d5040405220fd4083f75ac051cc30a4795040409abbf14982f75ac0aba7a0ec77504040edcdb92583f75ac0a6d6fb8d7650404041a43a7881f75ac06c54f19073504040
  bbox:
  - -107.8673861
  - 32.6285268
  - -107.8670478
  - 32.6288989
publishable: false
footprint_problem: too-big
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
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000514 — Eby, Tom, Storage Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Rectangular stuccoed adobe single-file storage building (orig. house), corrugated metal hipped roof with gablets over original flat earthen roofs, windows bricked in 1972, 4 single doors each room, deep rooms. Photo 64 viewed: long blank facade, dark base band.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `315c1bee-2ee6-460f-94ed-f19af5adb5ec` v2, score 39.9, dist 0.1 m,
area 637.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
Nearest 0.1m score 39.9 but 637m2 footprint is merged/oversize vs 40x60ft boundary; model at photo scale centred anchor, flagged.
Anchor = footprint ring vertex-mean (-107.86720094, 32.62872982), never the NRHP point
(-107.86713156299999, 32.628641720000076).
Footprint problem: merged oversize footprint 637m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted 24×11 m main block on footprint axes
   (u at 135°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 6 front bays, 2 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.6 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Four tall front doors respaced evenly (0.125/0.375/0.625/0.875) on blank facade; front windows reduced to faint bricked-in panels; gablet shrunk; depth/ridge reduced toward 40x60 ft scale.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Plan corrected to documented 40x60 ft (was long/narrow merged-footprint proportions); invented side/rear windows replaced by bricked-in panels; doors taller, base band thinned.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
