---
nrhp_ref: 78003213
name: Foreman--Roberts, House
state: nevada
county: carson_city
city: Carson City
address: 1217 N. Carson St.
gers_id: ad24ca95-9664-4d5d-88d8-905bb933118d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7666636
lat: 39.171839375
eave_height_m: 3.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003213
anchor:
  lon: -119.7666636
  lat: 39.171839375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a55247220ff15dc08a5f0c40fe95434087f4801e0ff15dc0c49f974000964340cd0d3cad11f15dc0e819564c00964340986da7ad11f15dc0a7fcb506009643409ecebaeb11f15dc03cbc8c0700964340f1cc15ef11f15dc0308ad46afe9543406eeef9ab11f15dc0070b2769fe954340384e65ac11f15dc066e54d34fe95434009fb761211f15dc013e7f230fe954340d45ae21211f15dc0605628d2fd95434063748a9f10f15dc037d77ad0fd954340ceb4b39e10f15dc0315cc246fe954340a55247220ff15dc08a5f0c40fe954340
  bbox:
  - -119.7667196
  - 39.1718083
  - -119.7665478
  - 39.1718841
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78003213 — Foreman--Roberts, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf` (stage 4 = judge gate on stage 3);
stage-5 = candidate, pending independent re-judge.

## Evidence

Foreman-Roberts (James D. Roberts) House, 1217 N Carson, moved 10/3 (date truncated in OCR). NPS Text Section 7 + Photos viewed. T-plan, aligns E-W with wing facing S, approx 20x30 ft, 1.5 stories, Carpenter Gothic, rubble sandstone foundation, clapboard 5in exposure, grey with white trim, 2/2 double-hung, label trim S windows + W entry door (etched lite, transom), S facade ornate neo-Gothic double door with Gothic-arch sidelites, six first-level windows (2 S, 2 N, 2 W). Rear shed kitchen/garage removed.

## Match decision

Assumptive flagged: top score 30.5, dist 9.5 m (<=25 m), margin 7.9 over efc278c0 (215 m2, N, rejected larger/rear). Footprint 103 m2 larger than 20x30 ft house; model scaled to footprint, flag.
Anchor = footprint ring vertex-mean (-119.7666636, 39.171839375),
never the NRHP point [-119.76681879699998, 39.17191034800004]. Footprint 103.3 m2,
dist 9.5 m, score 30.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 7.0 m. Eave 3.9 m / ridge 7.0 m steep Carpenter Gothic gables photo proportion; Overture 8.19 m ML rejected as ridge+.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix (judge largest discrepancy first)

Rescaled to documented 20x30 ft (9.2x6.0 m T-plan) within footprint; Gothic double door/sidelites/transom detailed, label trim on S door/windows and W windows, six first-level windows as documented; undocumented chimney removed. Eave 3.6 m, total 6.3 m.
Regression check: openings kept regular/paired with no new overlapping or
irregular bays; silhouette details checked against Section 7/photos in
JUDGE.md (chimneys/dormers/tower/porch as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and package rebuilt. Verdict remains
HELD pending independent re-judge; no score claimed here.

## Judge reviews

# Judge review — 78003213 Foreman--Roberts, House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Footprint 103 m2 scales 20x30 ft T-plan cottage up; Gothic-arch sidelites/double door and label trim are simplified and chimney is not documented in evidence summary.
footprintProblem: too-big

## Assessment
Steep Carpenter Gothic T massing, clapboard grey/white palette and six-window rhythm broadly match photo.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Rescale to documented 20x30 ft within footprint, detail S Gothic door/sidelites and label trim, remove/justify chimney.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Rescaled to documented 20x30 ft and Gothic door/sidelites/label trim detailed with undocumented chimney removed, but house sits on oversize 103 m2 footprint/base slab and windows remain X-textured.
footprintProblem: too-big

Assessment: Steep Carpenter Gothic T massing, grey clapboard/white trim and six first-level windows broadly match photo.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
