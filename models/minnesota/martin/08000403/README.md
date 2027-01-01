---
nrhp_ref: 08000403
name: United States Post Office, Fairmont
state: minnesota
county: martin
city: Fairmont
address: 51-55 Downtown Plaza
gers_id: 312140e4-ca17-4621-8bef-4e6b93daf5f3
overture_version: 2
status: finished
held_reason: null
lon: -94.46205315
lat: 43.65236112
eave_height_m: 6.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000403
sculpt: sculpt.py
anchor:
  lon: -94.46205315
  lat: 43.65236112
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005b77989b949d57c099cf5e2283d3454031e1e187949d57c025b1a4dc7dd3454069aa27f38f9d57c0ba9e8d017ed345409340de06909d57c099fd704683d345405b77989b949d57c099cf5e2283d34540
  bbox:
  - -94.4621953
  - 43.6522785
  - -94.461911
  - 43.6524437
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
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

# 08000403 — United States Post Office, Fairmont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1926 Fairmont post office: one-story rectangular symmetrical Colonial/Georgian Revival, 61x69 ft, reddish-brown brick in American bond, buff limestone water table/sills, wide wooden dentiled cornice with parapet, flat tar-and-gravel roof, brick chimney; west elevation (Downtown Plaza/North Avenue) five bays with pedimented central entry, fluted pilasters, sidelights/transom, four steps and wrought-iron lampposts; north/south elevations five bays of tall 8x3 ft windows in recessed arches. Section 7 read in full; Photos PDF not digitized (banner page only), so text-only evidence, labelled as such.

## Match decision

Chosen GERS `312140e4-ca17-4621-8bef-4e6b93daf5f3` v2, score 90.0, dist 0.0 m,
area 403.1 m², sources OpenStreetMap, Microsoft ML Buildings, margin 72.7 over next candidate.
Score 90.0 point-in-footprint, area 403.1 m2 vs documented 61x69 ft (391 m2); footprint 22.5x17.8 m converges with documented dimensions.
Anchor = footprint ring vertex-mean (-94.46205315, 43.65236112), never the NRHP point
(-94.46205498799998, 43.65234419900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.2×22.8 m frame (u at 90°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 6.2 m / total 6.9 m. Eave 6.2 m (Overture height 6.26 m, consistent with one tall story) / parapet total 6.9 m.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 08000403 United States Post Office, Fairmont

Scores: 4/4/3.5/4/4.5 = 4.00
Verdict: PASS
Largest discrepancy: dentiled cornice/parapet and entry surround are simplified bands/pilasters; judged text-only as nomination photos are not digitized
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Against Section 7 text only (Photos PDF is a not-digitized banner, labelled as such): one-story symmetrical brick block, flat roof behind parapet, five-bay sides with tall arched windows, five-bay front with pedimented central entry, sidelights, steps, lampposts, limestone water table and brick chimney all present; footprint area/dimensions converge with documented 61x69 ft. Regression/detail: stage-3 = candidate; bays perfectly regular, no invented signage or dormers.
