---
nrhp_ref: 75002129
name: Rinckel Mansion
state: nevada
county: carson_city
city: Carson City
address: 102 N. Curry St.
gers_id: 82702bb6-934f-483e-b329-c68c4dcb9e4f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76816375000001
lat: 39.16415378
eave_height_m: 7.6
total_height_m: 11.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002129
anchor:
  lon: -119.76816375000001
  lat: 39.16415378
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ab1b391c27f15dc09b20ea3e0095434033ba281f27f15dc016a6ef3504954340cdba359f29f15dc02de8bd3104954340627a0ca029f15dc00f875bf404954340911216702af15dc0e607aef204954340fc523f6f2af15dc075ae2825049543402ba62d092bf15dc04b2f7b2304954340022780072bf15dc0be0a3a6b019543402c088ac429f15dc07c49be6d019543409748b3c329f15dc01ea3e13900954340ab1b391c27f15dc09b20ea3e00954340
  bbox:
  - -119.7682517
  - 39.1640694
  - -119.7680121
  - 39.1642137
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75002129 — Rinckel Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Rinckel Mansion, 102 N Curry (NW corner King/Curry, entrance E). NPS Text Section 7 + Photos pp.1-3 viewed. Approx 40x40 ft square, two stories, pressed grey brick, sandstone ashlar foundation, one-story six-sided porch centre E front between two canted bays, square/polygonal porch columns on pedestals, two-bay wood porch S wall of W wing with sheet-metal shed roof, three patterned chimneys, stamped sheet-metal hexagon roof, ornamental metal cresting, no dormers, bracketed cornice/panelled frieze, double door + etched-glass transom.

## Match decision

Assumptive flagged: top score 32.0 (<34), dist 8.0 m (<=25 m), margin 13.6; footprint 261 m2 covers main square + W wing. Accepted.
Anchor = footprint ring vertex-mean (-119.76816375000001, 39.16415378),
never the NRHP point [-119.76807079499997, 39.16399751900008]. Footprint 261.2 m2,
dist 8.0 m, score 32.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.4 m. Eave 7.6 m / ridge 10.4 m two-story photo proportion; Overture 4.88 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Hexagon roof raised/steepened (ridge 11.2 m) with cresting + finials; canted bays enlarged with bay windows; six-sided porch enlarged on pedestals (6 columns); three chimneys slimmed with patterned bands. Total height 11.55 m.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 75002129 Rinckel Mansion

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Stamped hexagon roof reads as flat/low hip, canted front bays and six-sided porch are undersized, and three patterned chimneys are oversized plain stacks.
footprintProblem: too-big

## Assessment
Two-story grey-brick square + W wing, porches and cresting intent present; footprint 261 m2 covers main+wing, assumptive 8 m.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Raise/segment hexagon roof with cresting, enlarge canted bays and polygonal porch on pedestals, slim patterned chimneys.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Stamped hexagon roof still reads hip-like rather than segmented/steep, openings sparse/X-textured, and 261 m2 footprint scales the 40x40 ft square plus W wing up.
footprintProblem: too-big

Assessment: Grey-brick two-story mass, canted bays, six-sided porch on pedestals, cresting and three slimmed patterned chimneys present.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
