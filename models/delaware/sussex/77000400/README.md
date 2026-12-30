---
nrhp_ref: '77000400'
name: St. Luke's Protestant Episcopal Church
state: delaware
county: sussex
city: Seaford
address: Front St.
gers_id: 00ba341d-f35d-4d00-9899-b92d82538458
overture_version: 2
status: finished
lon: -75.60883933333334
lat: 38.64377247777778
eave_height_m: 4.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000400
anchor:
  lon: -75.60883933333334
  lat: 38.64377247777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000008459b2f4e652c012482ea4685243403fdaa447f8e652c0b311e390685243404bfb8b45f8e652c001c9cfa16752434010255af2f8e652c0adca749e67524340bc26ffeef8e652c00d350a4966524340227cde43f8e652c06033654c66524340633d5a41f8e652c06dfbc33b65524340c4c7ccaaf4e652c061f1e54f65524340008459b2f4e652c012482ea468524340
  bbox:
  - -75.6089445
  - 38.6437144
  - -75.6086833
  - 38.6438184
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 5923ecf2-f79a-4fa2-aba0-1371ed8d0b4f
  judge_agent: 3b75c547-7373-4b4e-a871-49ad33bd945d
  fix_agent: 577ac490-e169-4b79-9b9b-2ebabc4efd81
  rejudge_agent: c851b750-fdb6-4e8c-8062-801fa06c1f27
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000400 — St. Luke's Protestant Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Evidence: NPS Text Section 7 + Photos pp.1-8 viewed (church pp.5 west tower, p.7 side; pp.1,3 parish house, NOT modelled). Brick (common bond) late Gothic Revival, reconstructed 1904 on 1843 walls/chancel: battlemented three-story tower with lancet windows and canopied front (west) door, lancets flanking tower, three sets of lancet stained-glass windows in side walls, slate gable roof with exposed rafters/flared eave over two-story nave, one-story chancel with more pronounced flare, concrete buttresses added 1943.
MATCH: top candidate chosen, exact name, point-in-footprint, score 140; parish house candidate d4cabaff (45 m, 532 m2) rejected by name/use. Footprint reads as tower (west) + nave/chancel rectangle; chancel inset east is inferred from p.7. Anchor unverified.

Identity confidence: confident — exact Overture name + point-in-footprint. Chosen GERS 00ba341d-f35d-4d00-9899-b92d82538458 v2,
score 140.0, dist 0.0 m, area 229.0 m2,
Overture height 4.833144187927246, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "St. Luke's Protestant Episcopal Church",
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'St. Luke's Protestant Episcopal Church'", 'road-name in building name']. NRHP point [-75.60881611399998, 38.64371876900003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60883933333334, 38.64377247777778), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.4 m, total 12.6 m. Nave eave 4.4/ridge 9.6 m, tower parapet 12.6 m from Photos pp.5,7 proportions (three-story battlemented tower); Overture height 4.83 m is below nave ridge, not used as total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix round
Tower parapet rebuilt solid and lower: continuous parapet wall to 11.85 m
with broad merlons/narrow crenels to 12.45 m (was thin separated spikes to
12.6 m), per Photo p.5. Chancel widened to the full-width east footprint
block (v-6.3..5.0, same as nave) with lower roof step; chancel openings moved
to the widened walls; plinths split to follow footprint blocks (no ledges);
buttresses changed from pale trim to concrete-grey. Render checked vs
Photos pp.5,7; lancets still render as shards in the isometric renderer.

## Judge reviews

# Judge — 77000400 St. Luke's Protestant Episcopal Church (independent, did not sculpt)

Final scores: 3.5/3.5/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Tower parapet is a crown of thin, tall, separated merlon spikes; photo p.5 shows a solid battlemented parapet with broad merlons — rebuild it solid and lower, and widen the chancel to the full-width east footprint block.
footprintProblem: none

Identity: confident — exact Overture name, point-in-footprint, score 140; tower-west + nave plan matches Photos pp.5,7; parish house correctly excluded.
Massing/roof 3.5: battlemented west tower, steep slate nave gable and lower one-story chancel read correctly; nave roof slightly dominates and chancel is inset on both sides.
Openings/bays 3.5: canopied west door, paired tower lancets, triple belfry lancets, flanking lancets and three paired side sets match text/photos; lancets render as irregular shards and chancel openings are inferred.
Features 3: buttresses, string courses and door canopy present, but merlons are spiky/thin (silhouette defect vs solid battlement) and buttresses are pale trim, not concrete-toned.
Materials/color 4: brick-red wall texture, slate-grey roof, dark glazing fit common-bond brick/slate text (render ignores wall texture).
Footprint fit 3: tower (u-9.1..-5.5, v-2.9..1.6) and nave match footprint outline, but footprint east block is full width (v-6.4..5.1 to u13.6) while model chancel narrows to v-5.2..3.9, leaving plinth ledges; anchor unverified.

## Re-Judge (independent, stage-5; did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Buttresses are dark two-tier boxes rather than the pale sloped concrete buttresses of Photo p.7, and chancel openings remain inferred.
footprintProblem: none

Stage-5 fixed the initial largest discrepancy: tower parapet is now a solid continuous wall to 11.85 m with broad merlons/narrow crenels to 12.45 m, matching the solid battlement in Photos pp.5,7 (no thin separated spikes), and the chancel is widened to the full-width east footprint block (v-6.3..5.0) with a lower roof step and plinths following the footprint blocks, so no plinth ledges remain. Massing 3.5 (battlemented west tower, steep slate nave gable, lower chancel; nave roof still slightly dominant), openings 3.5 (canopied west door, paired tower lancets, triple belfry lancets, flanking lancets, three paired side sets; lancets shard in the isometric renderer), features 3.5 (string courses, canopy, concrete-toned buttresses), materials 4.0 (brick-red common-bond texture, slate-grey roof, dark glazing per text; renderer ignores wall texture), footprint 3.5 (tower/nave/chancel follow outline; anchor unverified). No regression or unevidenced complexity. Fresh render of candidate.gltf (= rounds/stage-5.gltf) checked vs Photos pp.5,7.
