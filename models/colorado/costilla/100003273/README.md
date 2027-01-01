---
nrhp_ref: 100003273
name: Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall
state: colorado
county: costilla
city: Chama
address: SW corner of Cty. Rds. 223 & L7
gers_id: ed333df7-9f52-417a-bf80-3854e496f196
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.37520135
lat: 37.162529625
eave_height_m: 3.4
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003273
sculpt: sculpt.py
anchor:
  lon: -105.37520135
  lat: 37.162529625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000082621a3c02585ac08b677517cd94424040fdc28602585ac06ca4b61ecf9442409f72f15c04585ac0d2f99573ce944240e0d7481204585ac05cfd7d6bcc94424082621a3c02585ac08b677517cd944240
  bbox:
  - -105.3752663
  - 37.1624884
  - -105.3751364
  - 37.1625708
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003273 — Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge; text-only evidence. No judge scores claimed; awaiting independent judge.

## Evidence (text-only)

1920 one-story rectangular 31-9x20ft adobe lodge hall stuccoed walls concrete foundation, symmetrical front center entrance flanked 2/2 windows, side-gable asphalt rolled roof overhanging eaves exposed rafters, gable faces asphalt clad. Photos not digitized; text only.

## Match decision

Chosen GERS `ed333df7-9f52-417a-bf80-3854e496f196` v4, score 90.0, dist 0.0 m,
area 72.0 m², name None, sources ['Microsoft ML Buildings']. point-in score90.
Anchor = footprint ring vertex-mean (-105.37520135, 37.162529625), never the NRHP point [-105.37521974299995, 37.16255694500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.2×7.0 m block on footprint axes (u at 12.8°,
   front at +v), gable_u roof, eave 3.4 m / total 4.8 m.
2. Openings/features: 3 front bays, 1 floor(s), features: steps.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.24, 0.26, 1],
   texture adobe/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 100003273 Chama Sociedad Proteccion Mutua de Trabajadores Unidos (SPMDTU) Lodge Hall

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Text-only; photos not digitized.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Text-only evidence: side-gable 1-story adobe hall and close footprint read correctly, but roof overhang/plane is exaggerated and symmetrical center-entry front with 2/2 windows is not legible in render; exposed rafters absent.
footprintProblem: footprint 10.2x7m vs text 9.7x6.1m close
