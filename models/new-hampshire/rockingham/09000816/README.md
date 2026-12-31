---
nrhp_ref: 09000816
name: Portsmouth Harbor Light
state: new-hampshire
county: rockingham
city: New Castle
address: .3 mi. E. of Rt. 1B jct. with Wentworth Rd., Ft. Constitution SE corner
gers_id: 98f7ef28-c50d-4714-a72a-46fa6ad89412
overture_version: 1
status: finished
lon: -70.70861902222221
lat: 43.0710727
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000816.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000816.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000816
sculpt: sculpt.py
anchor:
  lon: -70.70861902222221
  lat: 43.0710727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000025e7c41e5aad51c0db430c8519894540f5a7435d5aad51c0d5e2f84619894540ea9d65715aad51c0949746dd18894540314dc7525aad51c0d0c99c781889454019afd40e5aad51c0ac21cc4818894540ba336ec559ad51c04714a46318894540b4e9639959ad51c07c2766bd18894540fcc6d79e59ad51c0a6304a2b198945409cecb0d359ad51c04c89247a1989454025e7c41e5aad51c0db430c8519894540
  bbox:
  - -70.7086452
  - 43.0710536
  - -70.7085937
  - 43.0710913
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000816 — Portsmouth Harbor Light

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

1878 Portsmouth Harbor Light: cast-iron conical tower ~48ft, 14ft diameter base, white, on octagonal 1804 masonry foundation ~30ft diameter (foundation not in footprint), 6 tiers plates, west segmental-arch door 6.5x2.8ft, 3 segmental-arch stair windows offset (east, NW, south tiers), 4 circular port-lights below gallery, circular platform 15ft diameter black brackets/railing, 10-sided lantern black parapet+glazing 3.5ft, 10-segment metal roof ventilation ball. Oil house/keeper dwelling separate resources not modelled. Text only (Photos PDF not digitized - placeholder image); photos embedded in text not separately rendered.

## Match decision

Identity: confident. Top 98f7ef28 score64.4 dist0.6m area13.0 name exact height15.0 - confident. Oil House 7dc25c2e rejected as separate resource.
Chosen GERS `98f7ef28-c50d-4714-a72a-46fa6ad89412` v1, score 64.4, dist 0.6 m,
area 13.0 m². Anchor = footprint ring vertex-mean
(-70.70861902222221, 43.0710727), never the NRHP point (-70.70858667099998, 43.07107377700004).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at 0°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Tower ~48ft=14.6m total verbatim; eave field = gallery 11.0m. Unseen elevations follow documented rhythm. Mapillary not used.

## Stage 5 fix

5. Tower tapered conically (14 ft base dia. to ~10 ft at gallery) with cast-iron plate tier seams and smooth (non-clapboard) finish; ~30 ft octagonal masonry foundation in trim with stepped top (documented; outside footprint, flagged); 4 circular port-lights below gallery, gallery railing on 8 sides and 8 brackets added; door/stair windows re-seated on the tapered shaft.

## Judge reviews

# Judge review — 09000816 Portsmouth Harbor Light
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Tower is a straight cylinder on a half-size black disc; taper it conically, add the ~30 ft octagonal masonry foundation, gallery railing/brackets and 4 circular port-lights.
footprintProblem: none
White tower, black gallery/lantern and 10-sided lantern roof with ventilation ball give the right overall silhouette and 48 ft height.
West door and three offset segmental-arch stair windows are placed per Section 7.
But the cast-iron shaft should taper from its 14 ft base; the model is untapered, and the foundation is roughly half the documented 30 ft diameter and black instead of masonry.
Missing port-lights, railing and brackets are silhouette-level omissions at this scale.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Lantern glazing and parapet are one undifferentiated black mass and stair/port-light openings are crude at this scale.
footprintProblem: none
Tower now tapers conically (14 ft base to ~10 ft gallery) with plate-tier seams, ~30 ft octagonal masonry foundation, 4 port-lights, gallery railing and brackets — all verified in render/code.
Foundation extends beyond the tower footprint as documented and flagged, not an identity problem; door/stair windows re-seated on the tapered shaft.
Strong improvement vs prior 3.20, no regression vs stage 3 silhouette.
