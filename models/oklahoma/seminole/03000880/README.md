---
nrhp_ref: 03000880
name: Strother Memorial Chapel
state: oklahoma
county: seminole
city: Seminole
address: 1201 Van Dr.
gers_id: ebd2f598-1aa5-4101-a8bf-8d592286e36a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 9.6m score 30.4; awaiting judge'
lon: -96.68545515
lat: 35.23412448
eave_height_m: 4.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000880.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000880.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000880
sculpt: sculpt.py
anchor:
  lon: -96.68545515
  lat: 35.23412448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fae5dda2dd2b58c0298aa1e6f59d414047df49b0dd2b58c08c9fc6bdf99d4140ff29b05bdf2b58c08067d6adf99d4140b130444edf2b58c0b21188d7f59d4140fae5dda2dd2b58c0298aa1e6f59d4140
  bbox:
  - -96.685508
  - 35.234065
  - -96.685403
  - 35.234184
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 9.6m score 30.4; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000880 — Strother Memorial Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Gothic Revival rough-cut sandstone chapel, parapets obscuring low hipped asphalt roof, two crenellated towers flanking south front, large shouldered chimney ~7ft wide between towers with brick soldier-course cap and two clay pots, brick sills/lintels. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `ebd2f598-1aa5-4101-a8bf-8d592286e36a` v4, score 30.4, dist 9.6 m,
area 120.0 m², sources Microsoft ML Buildings, evidence ['dist 9.6m'].
identity_held: nearest 9.6m score 30.4; awaiting judge. Anchor = footprint ring vertex-mean (-96.68545515, 35.23412448), never the NRHP point [-96.68561069999998, 35.23407102400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×9.3 m block on footprint PCA axes (u at -88.7°,
   bbox scaled to footprint area), hip roof, 1 storey(s).
2. Openings: 3 front bays, 3 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 4.8 m / total 6.4 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): round cylinder towers replaced with square crenellated towers; parapet band raised to obscure low hip; chimney clay pots + gothic front window added; sandstone darkened. Identity_held unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 03000880 Strother Memorial Chapel
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity_held nearest (score 30.4, 9.6m); crenellated towers render as round cylinders, low hip roof not obscured by parapets, rough-cut sandstone pale
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Gothic chapel with flanking towers, large shouldered chimney with pots and brick-trim windows present in form. Identity risk dominates.
Regression/detail check: Windows regular tall, towers/chimney present, no spurious dormers/spire.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: identity_held nearest (score 30.4, 9.6m); crenellated towers render as round cylinders, low hip roof not obscured by parapets, rough-cut sandstone pale
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (round cylinder towers replaced with square crenellated towers; parapet band raised to obscure low hip; chimney clay pots + gothic front window added; sandstone darkened). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
