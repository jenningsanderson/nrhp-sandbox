---
nrhp_ref: '77000755'
name: Martin County Courthouse
state: minnesota
county: martin
city: Fairmont
address: 201 Lake Ave.
gers_id: 781a09ed-f8e3-4ab5-886c-24a9a4ce9f5c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.46488412
lat: 43.65293128
eave_height_m: 13.0
total_height_m: 32.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000755
sculpt: sculpt.py
anchor:
  lon: -94.46488412
  lat: 43.65293128
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000000f61b37c69d57c01823128596d345407392f7bbc19d57c08134ad5e8fd345406eef6481c09d57c08c6665fb90d3454080eac48abf9d57c0e06af8718fd345409faae749be9d57c051d8ea1791d34540691ec022bf9d57c06eeb5d7292d34540ecbdf8a2bd9d57c043f0ae6994d345409db2e43bc29d57c069c70dbf9bd3454000f61b37c69d57c01823128596d34540
  bbox:
  - -94.4652231
  - 43.6528128
  - -94.4646995
  - 43.6531905
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000755 — Martin County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Martin County Courthouse: three stories, first story Marquette rain-drop sandstone, second/third Buff-Bedford limestone, concrete foundation, dentiled cornice and balustrade concealing low-pitched roof, windows/doors flanked by pilasters with entabulatures over main doors, central metal domed tower; documented 79x116 ft, 50 ft to roof top, dome 58 ft above roof, 108 ft ground to dome ball. Section 7 read; Photos PDF viewed (front with dome, modern security building to side).

## Match decision

Chosen GERS `781a09ed-f8e3-4ab5-886c-24a9a4ce9f5c` v1, score 37.6, dist 2.4 m,
area 933.0 m², sources OpenStreetMap, margin 8.5 over next candidate.
Score 37.6, dist 2.4 m, area 933.0 m2; footprint 39.8x26.8 m on axes vs documented 116x79 ft (35.4x24.1 m). Larger north-western candidate (1006 m2, score 29.1) rejected as the 1972 Security Building west of the courthouse described in the nomination.
Anchor = footprint ring vertex-mean (-94.46488412, 43.65293128), never the NRHP point
(-94.46511229699996, 43.65313342300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 39.9×26.8 m frame (u at -48.4°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 13.0 m / total 32.9 m. Documented heights: roof top 50 ft (15.2 m), dome ball 108 ft (32.9 m); eave/cornice 13.0 m.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 77000755 Martin County Courthouse

Scores: 3/3.5/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: central dome is a steep cone on a drum with no clock-tower articulation, and the hip roof is far more visible than the balustrade-concealed low-pitched roof documented
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

Three-story stone block with sandstone first story, limestone upper walls, dentiled cornice band, regular pilaster-flanked bay rhythm, main-door entablature/steps and documented total dome height are present; the larger north-western Security Building candidate was correctly rejected. Silhouette nevertheless reads conical rather than domed clock tower. Regression/detail: stage-3 = candidate; windows regular on all elevations, finial present, no invented chimneys/dormers.
