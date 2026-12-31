---
nrhp_ref: '94001307'
name: Jones County Courthouse and Confederate Monument at Ellisville
state: mississippi
county: jones
city: Ellisville
address: Bounded by Court, Holly, Calhoun and Ivy Sts.
gers_id: 47c61e8d-c080-42f1-94e4-7d18ed74aa65
overture_version: 2
status: finished
held_reason: null
lon: -89.19526215
lat: 31.60424493
eave_height_m: 10.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001307
sculpt: sculpt.py
anchor:
  lon: -89.19526215
  lat: 31.60424493
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000002b76ea804c56c023bda8ddaf9a3f409a03a9b9814c56c02ba62d09ab9a3f407d52921a7f4c56c0db2f44f3a59a3f40c6f3be967c4c56c06ca0af0fa19a3f40eb483f2b7a4c56c0d6671888af9a3f40de639fb67c4c56c092f01879b49a3f4089a18b3c7f4c56c02aff5a5eb99a3f40d0645af67f4c56c03eaa0606b59a3f40d0ee9062804c56c097c1bdd7b59a3f40be52f1da804c56c016a75a0bb39a3f40945d7a45814c56c03be5d18db09a3f40002b76ea804c56c023bda8ddaf9a3f40
  bbox:
  - -89.1954178
  - 31.6040201
  - -89.1949566
  - 31.604391
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001307 — Jones County Courthouse and Confederate Monument at Ellisville

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1908 two-story Classical Revival courthouse, beige brick, stone columns, glazed white terra-cotta trim, square plan, low hipped roof hidden by parapet, west tetrastyle two-story Ionic portico with balcony/pediment/cartouche 1908/anthemion, entablature/frieze, central double-leaf entrance/transom, 1/1 sash, north/south distyle-in-antis Ionic porticos/balconies, rear east seven windows per floor, corner pilasters/terra-cotta capitals, belt course/plaques. Confederate monument on west lawn: marble soldier on pedestal/tempietto of four Tuscan columns/stepped granite base (modelled simplified west of portico).

## Match decision

Chosen GERS `47c61e8d-c080-42f1-94e4-7d18ed74aa65` v2, score 103.5, dist 0.0 m,
area 985.0 m², sources OpenStreetMap, Microsoft ML Buildings. Score 103.5 point-in-footprint, named 'Jones County Courthouse', 985.0m2, 36.5x28.3m.
Anchor = footprint ring vertex-mean (-89.19526215, 31.60424493), never the NRHP point
(-89.19518389099994, 31.60417841700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.3×36.5 m frame (u at 90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 10.6 m / total 13.4 m from nomination/photo
proportion. Held/identity flags: monument simplified; drinking fountains not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Judge reviews

# Independent judge — Jones County Courthouse and Confederate Monument at Ellisville (94001307)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
footprintProblem: none

Largest discrepancy: North/south distyle-in-antis Ionic porticos are missing and the west pediment is a pyramid; Confederate monument tempietto/soldier is a simplified stack.

## Evidence comparison

1908 two-story Classical Revival courthouse, square plan, low hip behind parapet, west tetrastyle Ionic portico/balcony/pediment, seven rear windows per floor; model matches massing, portico columns/balcony, rear rhythm, beige brick/terra-cotta palette, footprint strong.

## Specific fix instructions

1. Add north/south porticos/balconies and true triangular pediment with cartouche.
2. Detail monument: stepped base, four Tuscan columns, soldier figure; corner pilasters/belt course.

## Regression / detail pass

Window rhythm regular; missing side porticos are omission, not regression.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
