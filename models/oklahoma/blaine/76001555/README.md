---
nrhp_ref: '76001555'
name: Okeene Flour Mill
state: oklahoma
county: blaine
city: Okeene
address: Off OK 51
gers_id: f04d75f7-caaf-4693-a255-32a6ce78cf00
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest 24.1m named Sooner Co-op Elevator, height
  16.1m; may be successor elevator on mill site; awaiting judge'
lon: -98.32059258
lat: 36.11755412
eave_height_m: 11.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001555
sculpt: sculpt.py
anchor:
  lon: -98.32059258
  lat: 36.11755412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a669abed819458c0d66f26a60b0f424082902c60829458c0464daa6c0e0f424008628f3f879458c07d5237610c0f4240f79a79cd869458c078b5dc99090f4240a669abed819458c0d66f26a60b0f4240
  bbox:
  - -98.320755
  - 36.11748
  - -98.32043
  - 36.117628
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest 24.1m named Sooner Co-op Elevator,
    height 16.1m; may be successor elevator on mill site; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001555 — Okeene Flour Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Three-story frame milling building with adjoining one-story warehouse/loading dock (1926 description); photo: tall white gabled mill lettered OKEENE MILLING COMPANY beside long low gabled warehouse on raised dock. Cache: cache-ok4-5 (Text/Photos PDFs; not-digitized labelled where applicable).

## Match decision

Chosen GERS `f04d75f7-caaf-4693-a255-32a6ce78cf00` v2, score 15.9, dist 24.1 m,
area 267.5 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 24.1m'].
identity_held: nearest 24.1m named Sooner Co-op Elevator, height 16.1m; may be successor elevator on mill site; awaiting judge. Anchor = footprint ring vertex-mean (-98.32059258, 36.11755412), never the NRHP point [-98.32028073599997, 36.117362410000055].

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.6×9.7 m block on footprint PCA axes (u at 14.4°,
   bbox scaled to footprint area), gable_u roof, 3 storey(s).
2. Openings: 5 front bays, 2 side bays per floor per evidence/photo rhythm.
3. Features/materials: documented features in sculpt.py stage-3 section; wall/roof/accent
   palette from evidence; lettering not modelled.

Heights eave 11.0 m / total 14.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix

5. Fix (stage-5, `rounds/stage-5.gltf` = candidate): warehouse loading doors/dock windows + mill lettering band made readable. Identity_held (possible successor elevator) unchanged. Regression check vs stage-3: no added complexity without documented/judge-cited evidence; regular windows/silhouette unchanged except as noted. Re-judge pending (separate agent).

## Judge reviews

# Judge — 76001555 Okeene Flour Mill
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-5 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: identity_held nearest named Sooner Co-op Elevator may be successor on mill site (score 15.9, 24.1m); adjoining warehouse/loading dock and OKEENE MILLING lettering barely read
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story gabled mill mass with windows present, white frame suggested, but wrong-building/successor risk dominates.
Regression/detail check: Windows regular, gable roof correct, no spurious dormers/chimney; lettering absent.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: identity_held nearest named Sooner Co-op Elevator may be successor on mill site (score 15.9, 24.1m); adjoining warehouse/loading dock and OKEENE MILLING lettering barely read
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (warehouse loading doors/dock windows + mill lettering band made readable). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
