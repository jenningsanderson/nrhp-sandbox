---
nrhp_ref: '88000435'
name: Bullard Hotel
state: new-mexico
county: grant
city: Silver City
address: 105 S. Bullard St.
gers_id: 8d74ce41-169d-48ec-85de-cc1cdab23f59
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.27627833
lat: 32.77024423
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000435
sculpt: sculpt.py
anchor:
  lon: -108.27627833
  lat: 32.77024423
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000b3b112f3ac115bc07dfcefd29762404082f3f3f0af115bc07cb4386398624040e1404816b0115bc023b1ee6998624040a0adde3cb0115bc024d1cb2896624040721ea919ad115bc07e1ccd9195624040b3b112f3ac115bc07dfcefd297624040
  bbox:
  - -108.2763817
  - 32.7701895
  - -108.276181
  - 32.7702763
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 88000435 — Bullard Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 two-story brick Commercial Style hotel, flat/shed roof low concrete-capped brick parapets, symmetrical west front, centrally inset entry with balcony above, brick columns/railings loggia, 1916/Bullard lintel (lettering not modelled), decorative/dentil brick courses, segmental-arch side/rear openings, straight front lintels, one-story rear wing (1883 Palace core). Photos 1-2 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `8d74ce41-169d-48ec-85de-cc1cdab23f59` v1, score 90.0, dist 0.0 m,
area 136.3 m², sources OpenStreetMap, Overture name None.
Point-in-footprint but chosen footprint is a 136m2 fragment of the long hotel; neighbouring 399/232m2 footprints are adjacent blocks; model at photo scale centred on anchor, flagged.
Anchor = footprint ring vertex-mean (-108.27627833, 32.77024423), never the NRHP point
(-108.27633798799997, 32.770241214000066).
Footprint problem: fragment footprint 136m2 vs long two-story hotel; anchor may be off-centre.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×12 m main block on footprint axes
   (u at 90°, front at +v), roof flat, plus documented wings where present.
2. Openings/features: 9 front bays, 4 side bays, 2 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 7.0 m / total 7.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Central recessed entry/loggia bay with arch, wider balcony+rail on piers, lintel panel, front dentil brackets and decorative brick courses; rear Palace-core wing given arched openings and flat parapet roof.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Loggia rebuilt inset: brick piers proud, recessed back wall/arch/entry set in, larger balcony on brick columns, centre windows removed, brick lightened toward photo, rear wing demoted.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
