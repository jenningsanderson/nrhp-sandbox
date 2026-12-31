---
nrhp_ref: 82002310
name: All Saints Church of Eben Ezer
state: colorado
county: morgan
city: Brush
address: 120 Hospital Rd.
gers_id: 8b5f44ca-fd1e-4423-ab01-e4d4bc8240f6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.64407161428572
lat: 40.25442678571428
eave_height_m: 8.8
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002310
sculpt: sculpt.py
anchor:
  lon: -103.64407161428572
  lat: 40.25442678571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000fce2529536e959c00023c38597204440d026874f3ae959c0ca9937989720444053c0875c3ae959c00fa1a58691204440ca38a16b3ae959c04229b5728a2044407283465538e959c0482ea4688a204440f6f46cb136e959c078b240608a204440fce2529536e959c00023c38597204440
  bbox:
  - -103.6441907
  - 40.2542229
  - -103.6439565
  - 40.2546263
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002310 — All Saints Church of Eben Ezer

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; assumptive nearest 12.1m; footprint long basilica+annex. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Wire-cut brick basilica church steep gable stone-capped stepped gable ends, off-center Gothic compound-arch entrance, Gothic windows incl 7 clerestory, bell tower completed 1951. Photo1 viewed: stepped gable+tower.

## Match decision

Chosen GERS `8b5f44ca-fd1e-4423-ab01-e4d4bc8240f6` v2, candidate #0, score 27.9, dist 12.1 m,
area 861.9 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 12.1m'].
Footprint problem: assumptive nearest 12.1m; footprint long basilica+annex.
Anchor = footprint ring vertex-mean (-103.64407161428572, 40.25442678571428), never the NRHP point [-103.64429587499995, 40.25415107400005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 45.0×20.9 m block on footprint axes (u at 91.4°,
   front at +v), gable roof, eave 8.8 m / total 12.8 m.
2. Openings/features: 5 front bays, 1 floor(s), gothic windows, central door;
   features: tower,cross,steps.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.56, 0.3, 0.22, 1] roof [0.35, 0.32, 0.3, 1],
   texture brick. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 82002310 All Saints Church of Eben Ezer

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 2.5, features 2, materials/color 3.5, footprint fit 2.5 (mean 2.70)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: stone-capped stepped gable ends and tall bell tower reduced to token; long footprint includes annex beyond basilica
footprintProblem: too-big
