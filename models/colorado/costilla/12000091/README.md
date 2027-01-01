---
nrhp_ref: 12000091
name: Capilla de Viejo San Acacio
state: colorado
county: costilla
city: Viejo San Acacio
address: 14152 Cty. Rd. 14.8
gers_id: 80b6748b-eea3-4970-a7b4-5520b7f31e48
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.508523125
lat: 37.2018278625
eave_height_m: 5.0
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000091.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000091.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000091
sculpt: sculpt.py
anchor:
  lon: -105.508523125
  lat: 37.2018278625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e2bb838e8c605ac0d514b7c0d4994240e8d77b968c605ac0161eea2dd4994240077360de88605ac0f91ee4abd3994240136635b888605ac0d43c9171d699424053bc804d8c605ac074be8eeed6994240d03989528c605ac098ae168ed69942404137ead78c605ac0ce65b49fd6994240b2aa14f18c605ac0220e23ced4994240e2bb838e8c605ac0d514b7c0d4994240
  bbox:
  - -105.5086024
  - 37.2017722
  - -105.5083447
  - 37.2018717
publishable: false
footprint_problem: nearest
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000091 — Capilla de Viejo San Acacio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; identity assumptive at 52m, text-only. No judge scores claimed; awaiting independent judge.

## Evidence (text-only)

Ca.1910/38 one-and-half-story 63x27ft rectangular adobe church faces east, earthen plaster, buttresses east facade + apse corners, wood-shingle gable roof, pyramidal-roof bell tower over eastern entrance bronze bell 1912, pointed-arch gable window, 2 sash windows each nave side, double doors. Photos not digitized.

## Match decision

Chosen GERS `80b6748b-eea3-4970-a7b4-5520b7f31e48` v2, score 0, dist 51.5 m,
area 202.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. nearest 51.5m, size/shape convergence only; no closer candidate.
Anchor = footprint ring vertex-mean (-105.508523125, 37.2018278625), never the NRHP point [-105.50776406799997, 37.20185200200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.4×22.3 m block on footprint axes (u at 85.1°,
   front at +v), gable_v roof, eave 5.0 m / total 8.5 m.
2. Openings/features: 3 front bays, 1 floor(s), features: belfry cross buttress arch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.82, 0.72, 0.58, 1] roof [0.62, 0.48, 0.36, 1],
   texture adobe. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 12000091 Capilla de Viejo San Acacio

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Text-only; photos not digitized.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity is assumptive: nearest footprint is 51.5m away, beyond the 25m rule, so the modelled building may not be the capilla; pyramidal bell tower/buttresses are only weakly legible though nave massing/cross read.
footprintProblem: nearest footprint 22.3x9.4m vs text 19.2x8.2m at 51.5m - flagged assumptive identity
