---
nrhp_ref: '79003715'
name: Avoca Public School
state: minnesota
county: murray
city: Avoca
address: Cole Ave. and 2nd St.
gers_id: 4a130b01-f922-4159-962a-083feb5b762b
overture_version: 4
status: finished
held_reason: null
lon: -95.64754308
lat: 43.94713035
eave_height_m: 7.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003715
sculpt: sculpt.py
anchor:
  lon: -95.64754308
  lat: 43.94713035
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000601c018173e957c0f39a0de83bf945408a45c2ad71e957c0d1d09a7a38f94540af8339306fe957c09ab1683a3bf94540bafa0c0371e957c0bc7bdba73ef94540601c018173e957c0f39a0de83bf94540
  bbox:
  - -95.6476748
  - 43.9470361
  - -95.6474114
  - 43.9472246
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003715 — Avoca Public School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Red brick two-story Avoca Public School, rectangular plan, projecting front-facade entrance extension with gable roof and original bell tower atop it, raised rough-cut stone basement with stone water table, tall double-hung windows with heavy stone sills/lintels, three windows per floor on each end, paired rear windows, five small arched windows in each end gable. Section 7 read; Photos PDF viewed (end elevation with bell tower and chimney).

## Match decision

Chosen GERS `4a130b01-f922-4159-962a-083feb5b762b` v4, score 90.0, dist 0.0 m,
area 225.3 m², sources Microsoft ML Buildings, margin 84.5 over next candidate.
Score 90.0 point-in-footprint, area 225.3 m2, margin 84.5 over next candidate; rotated square-ish footprint 16.4x15.6 m on footprint axes.
Anchor = footprint ring vertex-mean (-95.64754308, 43.94713035), never the NRHP point
(-95.64755739799995, 43.94707755100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×15.6 m frame (u at 33.4°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 7.5 m / total 12.5 m. Eave 7.5 m / ridge 10.8 m / bell tower total 12.5 m from two stories on raised basement and photo proportion.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 79003715 Avoca Public School

Scores: 3.5/3.5/3/4/4.5 = 3.70
Verdict: PASS
Largest discrepancy: bell tower is a small solid stage with pyramid cap rather than the open belfry in the photo, and the five arched gable windows appear only on the front, not in each end gable
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Red-brick two-story block on raised stone basement with water table, three tall windows per floor on each end, paired rear windows, projecting entrance extension and chimney match Section 7/photo; point-in-footprint match is strong. Entrance/bell-tower silhouette is undersized relative to the photo. Regression/detail: stage-3 = candidate; openings regular and evenly spaced, chimney present, no statue/spire-type silhouette confusion beyond the simplified belfry.
