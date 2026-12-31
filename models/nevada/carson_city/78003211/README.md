---
nrhp_ref: 78003211
name: Lakeview House
state: nevada
county: carson_city
city: Carson City
address: U.S. 395 S of E. Lake Blvd.
gers_id: 6fe8f356-0bc0-4526-a6dc-ab926fb56db6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.804603775
lat: 39.20810535
eave_height_m: 4.9
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003211.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003211.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003211
anchor:
  lon: -119.804603775
  lat: 39.20810535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000d589157ff35dc0cfc941bfa59a4340b334a61680f35dc082604491a49a434060c9552c7ef35dc0969526a5a09a4340e409ce2a7df35dc0e3fe23d3a19a434000d589157ff35dc0cfc941bfa59a4340
  bbox:
  - -119.8046929
  - 39.2080275
  - -119.8045146
  - 39.2081832
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003211 — Lakeview House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Lakeview House (watermaster's house), US 395 S of E Lake Blvd. NPS Text Section 7 + Photos viewed. Frame, white, L-shaped plan long axis N-S, faces E, stone ashlar foundation (skirt N), shiplap + water table, 1/1 double-hung single/paired, covered porch E entry continuing around N end, turned columns, shallow hipped porch roof, scrollwork frieze, railing, wood-shingle gable roofs over wings, boxed eave/frieze, two brick chimneys at ridge.

## Match decision

Assumptive flagged: top score 30.6, dist 9.4 m (<=25 m), margin 30.6, ML-only footprint 111 m2 rotated to road; frame u at -53 deg along footprint long axis, porch on +v (NE/E) side.
Anchor = footprint ring vertex-mean (-119.804603775, 39.20810535),
never the NRHP point [-119.80459365699994, 39.20794394700005]. Footprint 110.9 m2,
dist 9.4 m, score 30.6, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 7.8 m. Eave 5.2 m / ridge 7.8 m (bedrooms up) photo proportion; Overture 6.25 m ML between.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Eave lowered 5.2->4.9 m, wing gable roofs lowered/split (ridge 7.0/6.55 m); wrap porch deck, frieze band, N-end porch roof/railing, turned columns with bases/capitals, L-junction corner boards. ML-footprint assumptive flag unchanged.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003211 Lakeview House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/3/2.5/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Roof is oversized/steep and L-plan wings merge; E/N wrap porch with turned columns, scroll frieze and railing barely reads against entry photo.
footprintProblem: assumptive

## Assessment
White frame shiplap, stone foundation, paired windows and two ridge chimneys present; ML-only 111 m2 footprint 9.4 m away.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Lower/split wing gable roofs, build wrap porch with columns/railing/frieze, verify ML footprint orientation/anchor.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 2.5/3/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Wing roofs lowered/split and wrap porch built, but roof still oversized/steep and L-plan wings merge; E/N porch columns/railing/frieze barely read and a chimney sits on the roof slope; ML-only footprint 9.4 m away.
footprintProblem: assumptive

Assessment: White frame shiplap, stone foundation, paired windows and two ridge chimneys present.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
