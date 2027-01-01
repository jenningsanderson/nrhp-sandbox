---
nrhp_ref: '15000580'
name: Seminole Municipal Building
state: oklahoma
county: seminole
city: Seminole
address: 401 N. Main St.
gers_id: f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.66886854
lat: 35.22681434
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000580
sculpt: sculpt.py
anchor:
  lon: -96.66886854
  lat: 35.22681434
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000cde67118cc2a58c0eded3b2b0e9d414062a64819cc2a58c02f2581bc0d9d41405473b9c1d02a58c05ed72fd80d9d4140fa6f6fc8d02a58c0b3e1fac10a9d4140ca5b64f1d12a58c0ef9d87c90a9d4140faf609fbd12a58c068846d7a069d414023b836f9d22a58c07ac14c80069d4140cab4ecffd22a58c063b9008f039d414077ed77cdd02a58c0ab7f6b82039d4140f46a80d2d02a58c0b2d2495b019d41400fed084ccc2a58c082209b3f019d4140926f0047cc2a58c07bcdbc66039d41401bfa8271cb2a58c0930f8b62039d41405ca4f55ccb2a58c035bade910c9d4140df8211a0cb2a58c05f398c930c9d41408c84b69ccb2a58c09aefe0270e9d4140cde67118cc2a58c0eded3b2b0e9d4140
  bbox:
  - -96.669128
  - 35.226601
  - -96.668662
  - 35.226995
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000580 — Seminole Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1936 Art Deco municipal building 114x141ft, central block with wings, buff face brick running bond, soldier course under metal parapet coping, recessed window bays with piers topped by floral cast-concrete plaques, concrete sills/footing, east primary entry; Photos PDF not digitized, text read. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f10b85dc-d4cb-4d5d-8dc5-a2464f9c6a58` v4, score 90.0, dist 0.0 m,
area 1438.7 m², sources Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m'].
awaiting judge; photos not digitized. Anchor = footprint ring vertex-mean (-96.66886854, 35.22681434), never the NRHP point [-96.66897799999998, 35.22677700000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.5×35.6 m block on footprint PCA axes (u at 44.1°,
   bbox scaled to footprint area), flat roof, 2 storey(s).
2. Openings: 9 front bays, 7 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 8.6 m / total 10.2 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): recessed-bay piers + larger floral-plaque panels + soldier course + parapet coping + east entry made readable; buff brick deepened. Text-only evidence unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 15000580 Seminole Municipal Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Photos not digitized text-only; recessed bays/piers with floral plaques, soldier course/coping and east entry barely read in slab mass
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Art Deco municipal central block/wings 114x141ft, buff brick and regular windows present; point-in footprint area close. Text-only evidence limits features credit.
Regression/detail check: Windows regular recessed bays, no spurious dormers/chimney; plaque detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Photos not digitized text-only; recessed bays/piers with floral plaques, soldier course/coping and east entry barely read in slab mass
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (recessed-bay piers + larger floral-plaque panels + soldier course + parapet coping + east entry made readable; buff brick deepened. Text-only evidence unchanged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
