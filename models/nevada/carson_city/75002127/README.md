---
nrhp_ref: 75002127
name: U.S. Mint
state: nevada
county: carson_city
city: Carson City
address: 600 N. Carson St.
gers_id: a9897b9f-0b73-4ce8-8c61-7fe45fa63ee2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7673160076923
lat: 39.16750084615384
eave_height_m: 10.0
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75002127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75002127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75002127
anchor:
  lon: -119.7673160076923
  lat: 39.16750084615384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000006a882afc19f15dc0b2b8ffc87495434027e9503c1df15dc0b8bdeebe74954340fd69a33a1df15dc024eaaae573954340330a383a1df15dc0cbd2f313739543405cce00721df15dc0cbd2f31373954340d32f116f1df15dc0aa8482ad6d954340c7b205291df15dc0aa8482ad6d954340fd529a281df15dc0464f80176c954340ab49a6f919f15dc0404a91216c9543409f28bffb19f15dc0e66e21d96d954340cf5037ab19f15dc07a2ef8d96d954340764dedb119f15dc024a82be972954340e1e93af919f15dc090e854e8729543406a882afc19f15dc0b2b8ffc874954340
  bbox:
  - -119.7674222
  - 39.1673612
  - -119.7671917
  - 39.1676265
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75002127 — U.S. Mint

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

U.S. Mint (1866-69), 600 N Carson. NPS Text Section 7 (HABS Nev-13-22) + Photos pp.1-3 viewed (1879 SE view, 1974 W annex). Two-story cruciform plan, main 58x88 ft five/seven bays, 12x15 ft entrance porch E, rock-faced random ashlar sandstone, string course at 2nd floor, projecting gabled central pavilions E/W, porch piers of coupled Tuscan pilasters with segmental arches + parapet, eight granite steps, chimneys removed above roof (historic photo shows many). West wing 27x86 ft + modern annexes are separate masses, NOT modelled.

## Match decision

Top candidate, score 90, point-in-footprint; margin 55.9 over a23cd971 (west annex complex, rejected as not the main Mint). Accepted; footprint 548 m2 vs main block 58x88 ft.
Anchor = footprint ring vertex-mean (-119.7673160076923, 39.16750084615384),
never the NRHP point [-119.76733604199995, 39.16739344400003]. Footprint 548.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.0 m, total 12.6 m. Eave 10 m / ridge 12.6 m from two tall stories + 1879 photo proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Chimneys removed above roof per Section 7 (historic-photo chimneys noted, not modelled); E/W pavilion string-course/cornice/corner pilasters, coupled Tuscan porch pilasters with capitals, segmental arches between piers, parapet cap. West wing/annexes still excluded/labelled.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 75002127 U.S. Mint

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/3/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Roof chimneys are modelled although Section 7 says chimneys were removed above roof, and cruciform central pavilions/segmental-arch porch piers are only implied; west wing/annexes excluded.
footprintProblem: wrong-shape

## Assessment
Two-story ashlar block, tall arched openings, string course and entrance porch/steps present; 548 m2 footprint vs 58x88 ft main block.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Remove/reduce chimneys to historic-photo-only note, sharpen E/W gabled pavilions, coupled Tuscan porch piers and parapet; keep annexes excluded and labelled.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3.5/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Chimneys correctly removed and porch piers/arches added, but cruciform E/W gabled pavilions still merge into one oversize hip-like roof and porch steps read detached; west wing/annexes remain excluded.
footprintProblem: wrong-shape

Assessment: Two-story ashlar block, tall arched openings, string course and segmental-arch porch present; 548 m2 footprint vs 58x88 ft main block.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
