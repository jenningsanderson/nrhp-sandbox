---
nrhp_ref: '96000491'
name: Noble Hotel
state: oklahoma
county: blaine
city: Watonga
address: 112 N. Noble St.
gers_id: 76562618-2f7b-408c-9f62-b73d2804fe7e
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 6.3m; 7.5x42.9m footprint matches documented
  25x130ft; awaiting judge'
lon: -98.4127613
lat: 35.84498775
eave_height_m: 7.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000491
sculpt: sculpt.py
anchor:
  lon: -98.4127613
  lat: 35.84498775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000987219926e9a58c068ad0dba29ec4140b6d0df956e9a58c08d47a98427ec414060d4a4ca669a58c0e017f26327ec41404276dec6669a58c0bb7d569929ec4140987219926e9a58c068ad0dba29ec4140
  bbox:
  - -98.413
  - 35.844952
  - -98.412523
  - 35.845023
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 6.3m; 7.5x42.9m footprint matches
    documented 25x130ft; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000491 — Noble Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1912 two-story 25ft-wide x130ft-deep brick Prairie Commercial hotel, buff face brick west facade, stepped parapets west/south, corbelled dentil tiers at second-floor roofline, namestone in center parapet step, storefront+porch (balcony removed/restored from photos). Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `76562618-2f7b-408c-9f62-b73d2804fe7e` v4, score 33.7, dist 6.3 m,
area 319.8 m², sources Microsoft ML Buildings, evidence ['dist 6.3m'].
identity_held: nearest 6.3m; 7.5x42.9m footprint matches documented 25x130ft; awaiting judge. Anchor = footprint ring vertex-mean (-98.41276130, 35.84498775), never the NRHP point [-98.41279529399998, 35.844897236000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.9×7.5 m block on footprint PCA axes (u at -0.6°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 3 front bays, 10 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 7.2 m / total 8.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): porch/balcony/namestone were at v=W2 (detached ~17m beyond the 7.5m-deep block); moved to the narrow west end (u=W2); stepped parapet tiers + dentil brackets + namestone panel + balcony tier added attached; buff brick deepened. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 96000491 Noble Hotel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/3 = 2.8
Verdict: HELD
Largest discrepancy: stepped parapets, corbelled dentil tiers, namestone and storefront porch/balcony render detached/floating at far end; buff brick pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long narrow 25x130ft hotel footprint matches documented (7.5x42.9m, score 33.7) with regular side windows. Identity_held nearest but size convergence strong; parapet/porch detail weak.
Regression/detail check: Windows regular, parapet steps present detached, no spurious dormers/chimney; namestone blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: stepped parapets, corbelled dentil tiers, namestone and storefront porch/balcony render detached/floating at far end; buff brick pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (porch/balcony/namestone were at v=W2 (detached ~17m beyond the 7.5m-deep block); moved to the narrow west end (u=W2); stepped parapet tiers + dentil brackets + namestone panel + balcony tier added att…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
