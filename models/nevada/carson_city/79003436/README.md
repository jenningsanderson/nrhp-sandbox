---
nrhp_ref: 79003436
name: Sadler, Gov. Reinhold, House
state: nevada
county: carson_city
city: Carson City
address: 310 Mountain St.
gers_id: 70a3cf8d-0dbb-48ac-ae8b-f238742696b3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.77332178333334
lat: 39.16509035
eave_height_m: 4.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003436.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003436.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003436
anchor:
  lon: -119.77332178333334
  lat: 39.16509035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006c1beb877df15dc0554d10751f954340a8d7778f7df15dc0074e6cf420954340e43a7c887cf15dc0bf87010121954340e451859a7cf15dc0b229fcbe249543406580553f80f15dc0a0be0a9524954340f40c2b2680f15dc0675cdd561f9543406c1beb877df15dc0554d10751f954340
  bbox:
  - -119.7734526
  - 39.1650189
  - -119.7732259
  - 39.1651839
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003436 — Sadler, Gov. Reinhold, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Gov. Reinhold Sadler House, 310 Mountain. NPS Text Section 7 + Photos viewed. 1.5-story 17-room frame L, shiplap painted white, two front bays (one beneath front gable off-centre S, one near SE corner) trimmed in black with ornament, wide wood porch across E front 16x35 ft restored with railing/heavy balusters, side porch S enclosed, single brick chimney E-W ridge + two metal, transoms, 1/1 double-hung, moderate gable roof step-down front-to-rear, asbestos over wood shingle, no dormers, boxed cornice/plain frieze. Stable moved to rear family room; garage SW separate, NOT modelled.

## Match decision

Assumptive flagged: top score 30.3, dist 9.7 m (<=25 m), margin 11.9, ML-only footprint 314 m2. Accepted.
Anchor = footprint ring vertex-mean (-119.77332178333334, 39.16509035),
never the NRHP point [-119.77327056999997, 39.16527022100007]. Footprint 314.4 m2,
dist 9.7 m, score 30.3, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.9 m, total 7.6 m. Eave 4.9 m / ridge 7.6 m 1.5-story photo proportion; Overture 5.03 m ML ~ eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Porch reduced to documented 16x35 ft (4.9x10.7 m) with lower roof pitch, heavy balusters; off-centre front gable narrowed/raised over its bay, step-down roof clarified; black trim on both front bays, two metal chimneys added.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 79003436 Sadler, Gov. Reinhold, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Wide E porch roof dominates and step-down L roof/front gable off-centre bay do not read; black-trimmed front bays and heavy balusters simplified.
footprintProblem: assumptive

## Assessment
White shiplap 1.5-story L, porch across front, chimneys and no dormers correct; ML-only 314 m2, 9.7 m.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Reduce porch roof pitch/depth to 16x35 ft, restore off-centre front gable bay + SE bay black trim, add railing/balusters.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Porch reduced to 16x35 ft with heavy balusters and black bay trim added, but porch roof still dominates and step-down L roof/off-centre front gable bay do not read clearly; ML-only 314 m2 footprint 9.7 m away.
footprintProblem: assumptive

Assessment: White shiplap 1.5-story L, front porch, brick plus two metal chimneys and no dormers correct.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
