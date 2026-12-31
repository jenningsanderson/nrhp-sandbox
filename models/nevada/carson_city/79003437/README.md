---
nrhp_ref: 79003437
name: Ormsby-Rosser House
state: nevada
county: carson_city
city: Carson City
address: 304 S. Minnesota St.
gers_id: 81ae5b28-4d3c-4a9e-b39c-ee1bc24484f8
overture_version: 2
status: finished
held_reason: null
lon: -119.770629
lat: 39.162176
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003437
anchor:
  lon: -119.770629
  lat: 39.162176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d503e62153f15dc07d76c075c5944340d503e62153f15dc0b6bb07e8be944340dd28b2d650f15dc0b6bb07e8be944340dd28b2d650f15dc07d76c075c5944340d503e62153f15dc07d76c075c5944340
  bbox:
  - -119.770699
  - 39.162076
  - -119.770559
  - 39.162276
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003437 — Ormsby-Rosser House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Ormsby-Rosser House, 304 S Minnesota (1862-63, N wing 1870). NPS Text Section 7 + Photos viewed. 1.5-story brick, faces E, original rectangular E-W axis + lean-to rear kitchen, 1.5-story N wing projecting 13 ft, pressed brick painted common bond, paired 6/6 first-level windows segmental heads/hood molds/brick bracket sills, E/N gable windows 8/8 with lancet panes + diamond light + label hood, granite foundation. Porch removed 1950s; S bay replaced by 1960 addition; rear carport/room recent - flagged, simplified.

## Match decision

Top score 90, point-in-footprint, margin 52.9; adjacent 95b474a7 N is duplicate-adjacent fragment, rejected. Footprint 269 m2.
Anchor = footprint ring vertex-mean (-119.770629, 39.162176),
never the NRHP point [-119.77060679599998, 39.162270498000055]. Footprint 268.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6 m / ridge 7.6 m 1.5-story gable photo proportion; Overture 3.76 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

E front rebuilt as four paired segmental windows with hood-mold and bracket-sill bands + sill brackets; E/N gable diamond lights added; N-wing roof junction flashing/eave cleaned. 1960 S-bay addition and rear carport labelled, not modelled.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 79003437 Ormsby-Rosser House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Paired segmental windows with hood molds and lancet/diamond gable windows are sparse/simplified; N wing/lean-to roof junction warped. Photo 1 is birdseye, so judged mainly vs Section 7.
footprintProblem: none

## Assessment
1.5-story brick E-W house + N wing, point-in-footprint 269 m2, granite foundation palette correct.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Add paired window rhythm/hood molds/bracket sills and gable lancet windows, clean roof junction; label 1960/rear additions.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3.5/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Paired segmental windows with hood molds/bracket sills and E/N diamond gable lights now present; largest remaining discrepancy is the warped N-wing/lean-to roof junction and hip-like main roof.
footprintProblem: none

Assessment: 1.5-story brick E-W house plus N wing, granite foundation, point-in-footprint 269 m2; 1960/rear additions labelled not modelled. Meets pass bar.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
