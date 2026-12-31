---
nrhp_ref: '72000811'
name: Vigil, Donaciano, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 518 Alto St.
gers_id: b16b41c2-39ec-4f98-87bf-bd5defa5615d
overture_version: 3
status: finished
held_reason: null
lon: -105.94657045909092
lat: 35.68769077272727
eave_height_m: 3.9
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000811
sculpt: sculpt.py
anchor:
  lon: -105.94657045909092
  lat: 35.68769077272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000200000017000000b3e7d77b967c5ac09bb3999e0bd84140bf08bf79967c5ac053ed2eab0bd841407d89c278977c5ac08f33f21e0cd84140ac94f9a2987c5ac0b0da464d05d84140414063cb977c5ac03f0bf8eb04d84140bebd6bd0977c5ac0e6d99bce04d841408301dfc8977c5ac092db40cb04d84140d0285dfa977c5ac09f477b7203d8414030d80ddb967c5ac09fbd440603d841400c303dab967c5ac09956f95404d841404f4244c5937c5ac03ab01c2103d84140204b7a73937c5ac0b0ac342905d84140a9e96976937c5ac0456c0b2a05d841404a6e032d937c5ac092031b7c06d84140685c3810927c5ac0b6c590f705d84140f7a05687927c5ac09f477b7203d84140864a6df3907c5ac0932930ae02d841406fdd280d907c5ac002b9c49107d8414015d4a6a0917c5ac00ed70f5608d84140d35746d9917c5ac044f0092307d841406eeb5d72927c5ac0af8c576a07d8414044f98216927c5ac07e0283ff08d84140b3e7d77b967c5ac09bb3999e0bd8414007000000ca3d1350977c5ac0261f16c506d841405a40b2ca967c5ac0d7193ad109d841404363dcc3947c5ac04ff4af9b08d8414096198057957c5ac0a488b1f105d8414018f5ff60967c5ac0cd91955f06d84140ef75525f967c5ac05c4c7d6a06d84140ca3d1350977c5ac0261f16c506d84140
  bbox:
  - -105.9468162
  - 35.6875818
  - -105.9462922
  - 35.6878699
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000811 — Vigil, Donaciano, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Single-story adobe house, natural adobe plaster, built around large interior patio, Territorial-period window/door frames from Loretto Academy, brick coping, large double doors on street entrance, tall arched windows with pedimented surrounds in photos, stone foundation. Photos 1-2 viewed (street facade, arched windows).

Nomination availability: Text digitized and read (description); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `b16b41c2-39ec-4f98-87bf-bd5defa5615d` v3, score 37.4, dist 2.6 m,
area 776 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top/nearest GERS, score 37.4, dist 2.6m, 776m2 patio-house trace at 518 Alto St. Assumptive nearest with patio plan matching description; anchor unverified.
Anchor = footprint ring vertex-mean (-105.94657045909092, 35.68769077272727), never the NRHP point
(-105.94641322299998, 35.687800534000075).

## Model / stages / palette / heights

1. Massing: Patio ring, single-story adobe wings. Envelope 41.7×28.0 m at 0° in footprint frame, centre offset (1.5,3.9) from anchor.
2. Openings/features: Tall arched Territorial windows, double street doors.
3. Refinement: Brick coping band, stone base, chimneys.

Heights eave 3.9 m / total 4.4 m: Single-story from nomination; Overture height 3.17m low for parapet.
Gaps/inference: Patio modelled as court between wings; later/earlier complex buildings east/west/south excluded per nomination.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Tall arched windows at scale with pedimented brick surrounds (heads + jambs), brick coping bands on street/rear wings, street double doors with pediment, stone foundation; natural adobe plaster explicit. Assumptive nearest match/anchor unchanged.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: ROOF pale flat [0.74,0.68,0.60]; brick confined to accent coping/pediments/canales, patio floor/portal/posts and patio-facing arches added; assumptive nearest match unchanged.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 72000811 Vigil, Donaciano, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`72000811-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Tall arched pedimented windows and brick coping are token; assumptive nearest match
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Patio-house ring around a large interior patio is preserved, which is the defining plan, on the nearest 776 m2 trace at 518 Alto St (2.6 m, assumptive). Natural adobe plaster is generic beige, Loretto Academy frames/arched surrounds and street double doors barely read.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Patio ring preserved; tall arched pedimented windows, brick coping, street double doors and stone foundation now read (az125/305). Brick-red colour covers whole roof, not just coping; assumptive nearest match.
Re-judge scores: 4/3.5/3.5/2.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Saturated red roof slab overstates brick coping
footprintProblem: none

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Pale flat roofs with brick confined to coping/pediments/canales, patio floor/portal/posts and patio-facing arches added; patio ring and tall arched windows read (az35/305). Assumptive nearest match remains.
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Assumptive nearest match; patio openings small at scale
footprintProblem: none
