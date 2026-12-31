---
nrhp_ref: 75002128
name: Nye, Gov. James W., Mansion
state: nevada
county: carson_city
city: Carson City
address: 108 N. Minnesota St.
gers_id: 8903084b-fe4b-470d-9c85-e60db0dd29d9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.770693225
lat: 39.1642782
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002128
anchor:
  lon: -119.770693225
  lat: 39.1642782
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000059ebd51151f15dc0d87b968c089543402e5d1cf054f15dc04f22c2bf0895434099b44e0155f15dc045f64196059543408fa2732351f15dc0ce4f16630595434059ebd51151f15dc0d87b968c08954340
  bbox:
  - -119.7708133
  - 39.1642269
  - -119.7705731
  - 39.1643295
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75002128 — Nye, Gov. James W., Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Gov. James W. Nye Mansion, 108 N Minnesota. NPS Text Section 7 + Photos pp.1-3 viewed (rear addition W, front bay). 1.5-story stone building, gable roof, front porch with stucco simulated joints behind it, bay windows (SW bay smaller/later, no matching trim), early rear wing addition, minor exterior alteration (HABS via Chambers).

## Match decision

Assumptive flagged: top candidate score 33.4 (<34) but dist 6.6 m (<=25 m), margin 28.6. Accepted on proximity + stone-house footprint 219 m2.
Anchor = footprint ring vertex-mean (-119.770693225, 39.1642782),
never the NRHP point [-119.77068984599998, 39.164385690000074]. Footprint 218.9 m2,
dist 6.6 m, score 33.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6 m / ridge 7.4 m, 1.5-story stone house photo proportion; Overture height 5.14 m is ML mean, not ridge.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

S bay rebuilt as taller vertical volume with cornice/corner trim; smaller later SW bay added plainer (no cornice, trim difference); front porch deck/entablature and stucco simulated joints behind porch; S-wall window moved out from behind bay.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 75002128 Nye, Gov. James W., Mansion

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Bay windows read as awning-like slabs and front porch/stucco-joint detail is missing; 1.5-story stone mass is long/low against rear-addition photo.
footprintProblem: assumptive

## Assessment
Stone texture/palette, gable roof, rear wing and bay positions broadly match Section 7; assumptive 6.6 m match, 219 m2.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rebuild SW/E bays as vertical bay volumes with correct trim difference, add front porch, verify anchor/identity before raising footprint score.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: Bays are now vertical volumes and front porch/stucco joints added, but 1.5-story stone mass still reads long/low under a dominant roof; assumptive 6.6 m match unverified.
footprintProblem: assumptive

Assessment: Stone palette, gable roof, rear wing, differentiated SW bay and porch broadly match Section 7/photos; 219 m2 footprint.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
