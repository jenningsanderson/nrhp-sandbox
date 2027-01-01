---
nrhp_ref: 90001422
name: Farmers State Bank Building
state: colorado
county: morgan
city: Fort Morgan
address: 300 Main St.
gers_id: dab5b95f-30ae-4cba-b08d-3affaa2a8219
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.80106907777777
lat: 40.250290444444445
eave_height_m: 5.8
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001422
sculpt: sculpt.py
anchor:
  lon: -103.80106907777777
  lat: 40.250290444444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005bc0bae042f359c0922639bb10204440879fa46549f359c0b6ce09eb10204440f8cdb34849f359c077ba980b01204440de2ba9c942f359c088f7771101204440d20ac2cb42f359c09d0df9670620444001fc53aa44f359c0748e4b66062044402a7b01ac44f359c036aca92c0a204440fbe5931543f359c0602b572e0a2044405bc0bae042f359c0922639bb10204440
  bbox:
  - -103.8013548
  - 40.2500319
  - -103.8009514
  - 40.2505163
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001422 — Farmers State Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; merged commercial-row footprint 1669m2; modelled bank only. No judge scores claimed; awaiting independent judge.

## Evidence (text-only (photos not digitized))

1-story rectangular buff Indiana limestone Art Deco/Moderne bank flat roof parapet, projecting west entrance bay dentiled cornice fluted pilasters, 3-bay facade setbacks, 9-bay south side, diamond leaded window over brass doors. Photos not digitized. Footprint merged row.

## Match decision

Chosen GERS `dab5b95f-30ae-4cba-b08d-3affaa2a8219` v1, candidate #0, score 90.0, dist 0.0 m,
area 1669.4 m², name None, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m'].
Footprint problem: merged commercial-row footprint 1669m2; modelled bank only.
Anchor = footprint ring vertex-mean (-103.80106907777777, 40.250290444444445), never the NRHP point [-103.80098684199999, 40.25011623900008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×16 m block on footprint axes (u at 93.8°,
   front at +v), flat roof, eave 5.8 m / total 6.6 m.
2. Openings/features: 3 front bays, 1 floor(s), rect windows, central door;
   features: steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.85, 0.78, 0.65, 1] roof [0.45, 0.43, 0.4, 1],
   texture limestone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 90001422 Farmers State Bank Building

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text-only (photos not digitized); candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2 (mean 2.60)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: projecting entrance bay with dentiled cornice/fluted pilasters, facade setbacks, 9-bay side and diamond leaded window absent; merged commercial-row footprint
footprintProblem: too-big
