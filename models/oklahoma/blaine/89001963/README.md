---
nrhp_ref: '89001963'
name: Gillespie Building
state: oklahoma
county: blaine
city: Geary
address: 102 E. Main St.
gers_id: bf8690fb-e3e4-4839-bf36-8116328c76e2
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 6.5m but 770m2 footprint is merged block
  vs narrow front; awaiting judge'
lon: -98.31691506
lat: 35.63080164
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001963.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001963.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001963
sculpt: sculpt.py
anchor:
  lon: -98.31691506
  lat: 35.63080164
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000041553b79479458c0b7c13f5bbdd041404ca4349b479458c09d11a5bdc1d04140daaed0074b9458c0a94995cdc1d0414062c0ed644b9458c0c7d8092fc1d04140e542e55f4b9458c05f121db8b9d04140cb72c8bc449458c0181ea0a0b9d04140cb72c8bc449458c07b05b353bdd0414041553b79479458c0b7c13f5bbdd04140
  bbox:
  - -98.317102
  - 35.630665
  - -98.316695
  - 35.630914
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 6.5m but 770m2 footprint is
    merged block vs narrow front; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001963 — Gillespie Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story brick commercial building; photo: narrow front with two tall round-arch upper windows, large round-arch storefront window, chamfered corner entry with pediment. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `bf8690fb-e3e4-4839-bf36-8116328c76e2` v2, score 33.5, dist 6.5 m,
area 769.7 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 6.5m'].
identity_held: nearest 6.5m but 770m2 footprint is merged block vs narrow front; awaiting judge. Anchor = footprint ring vertex-mean (-98.31691506, 35.63080164), never the NRHP point [-98.31717282299996, 35.63079901700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.9×24.1 m block on footprint PCA axes (u at -24.5°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 2 front bays, 6 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.4 m / total 8.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): detached trim line (v=W2, ~4m off building) removed to front parapet; two tall round-arch upper windows + large storefront arch + chamfered-corner entry/pediment made readable; brick darkened. Merged-block footprint unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 89001963 Gillespie Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: merged block 770m2 vs narrow front identity_held; two tall round-arch upper windows, large storefront arch and chamfered corner pediment entry on far front, detached trim line in render
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story brick commercial sub-block mass only, openings coded front hidden, brick pale.
Regression/detail check: Arched windows regular on front, no spurious dormers/chimney; corner entry detail weak.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/2.5/3/2 = 2.60
Verdict: HELD
Largest discrepancy: merged block 770m2 vs narrow front identity_held; two tall round-arch upper windows, large storefront arch and chamfered corner pediment entry on far front, detached trim line in render
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (detached trim line (v=W2, ~4m off building) removed to front parapet; two tall round-arch upper windows + large storefront arch + chamfered-corner entry/pediment made readable; brick darkened. Merged-…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
