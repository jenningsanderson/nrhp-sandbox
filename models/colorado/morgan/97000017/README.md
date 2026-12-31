---
nrhp_ref: 97000017
name: Knearl School
state: colorado
county: morgan
city: Brush
address: 314 S. Clayton St.
gers_id: e4983e59-045b-418c-9cf0-bc0d26a52004
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.62370599285714
lat: 40.25079892142857
eave_height_m: 5.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000017
sculpt: sculpt.py
anchor:
  lon: -103.62370599285714
  lat: 40.25079892142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000008e041a6ceae759c06926ce401b20444076c24b70eae759c0809076ed1c204440ab14f18cece759c015223bca1c204440d47c957cece759c087e354c61a2044403f5efef9ece759c075a675c01a204440280527ecece759c0719989d816204440ca92944feae759c03c10feea16204440caa99d61eae759c011154fe218204440ffbffbf4e9e759c0a0a124c918204440b2dd98f9e9e759c03b808f0b182044408f972485e8e759c0bdb497231a20444065e42cece9e759c00ad6dde11b20444053a74de6e9e759c0fee5a4411b2044408e041a6ceae759c06926ce401b204440
  bbox:
  - -103.6238389
  - 40.2506972
  - -103.6235669
  - 40.2508828
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97000017 — Knearl School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Brick school garden basement, hipped roof broad boxed eaves, projecting gable-roof main entry 7-step stoop brick balustrade pilasters entablature, double-hung sash concrete sills, 2 brick chimneys, rear hip extension. Photo1 viewed.

## Match decision

Chosen GERS `e4983e59-045b-418c-9cf0-bc0d26a52004` v2, candidate #0, score 36.1, dist 3.9 m,
area 320.4 m², name Brush Area Museum & Cultural Center, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 3.9m'].
Footprint problem: none.
Anchor = footprint ring vertex-mean (-103.62370599285714, 40.25079892142857), never the NRHP point [-103.62367195499996, 40.25066404100005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.0×22.9 m block on footprint axes (u at 166.7°,
   front at +v), hip roof, eave 5.0 m / total 7.2 m.
2. Openings/features: 7 front bays, 1 floor(s), rect windows, central door;
   features: chimney,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.58, 0.32, 0.24, 1] roof [0.35, 0.32, 0.3, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 97000017 Knearl School

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.20)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: projecting gable-roof main entry with stoop/balustrade/pilasters absent and rear hip extension not differentiated; broad-eave hip school massing matches
footprintProblem: none
