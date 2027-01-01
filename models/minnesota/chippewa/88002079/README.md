---
nrhp_ref: '88002079'
name: Chicago, Milwaukee and St. Paul Depot
state: minnesota
county: chippewa
city: Montevideo
address: S. First St. at Park Ave.
gers_id: 226ed86d-c4ea-46a2-8fc3-559c45c6d946
overture_version: 2
status: finished
held_reason: null
lon: -95.72270105
lat: 44.94152865
eave_height_m: 3.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002079
sculpt: sculpt.py
anchor:
  lon: -95.72270105
  lat: 44.94152865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008663b9542ee57c067ddf58887784640f598edaf43ee57c03f98ca91847846402d3421f73eee57c000a13f7e80784640c35554b33dee57c0d5e70f728378464008663b9542ee57c067ddf58887784640
  bbox:
  - -95.7228813
  - 44.9414213
  - -95.7225159
  - 44.9416362
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn13 3421f5a9
  judge_agent: mn13 judge 3870acae (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002079 — Chicago, Milwaukee and St. Paul Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1901 Chicago, Milwaukee and St. Paul passenger depot, Montevideo: one-story wood-frame standard-plan depot, hipped roof originally with decorative metal cresting, clapboard siding, bay window on south (trackside) facade, rectangular 1/1 and 2/2 sash, red brick platform on south side, enclosed entrance addition on south facade, basically intact exterior. Section 7 read; Photos PDF viewed (looking northwest, hip roof, bay, platform).

## Match decision

Chosen GERS `226ed86d-c4ea-46a2-8fc3-559c45c6d946` v2, score 43.3, dist 9.8 m,
area 311.3 m², sources OpenStreetMap, Microsoft ML Buildings, margin 22.8 over next candidate.
Score 43.3, dist 9.8 m, area 311.3 m2, Overture name 'Milwaukee Road Heritage Center' (depot's current use), margin 22.8; elongated 27.2x11.7 m footprint on NW-SE axes fits depot plan. Casey's/Topper's neighbours rejected by name/distance.
Anchor = footprint ring vertex-mean (-95.72270105, 44.94152865), never the NRHP point
(-95.72256520599996, 44.94163440300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.2×11.7 m frame (u at 149°, front at +v),
   roof/tower massing per nomination/photos as coded in stage 1 of `sculpt.py`.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented
   (stage 3); lettering not modelled.

Heights eave 3.9 m / total 6.1 m. Eave 3.9 m / hip ridge 6.1 m from one-story depot form and photo proportion; Overture height 3.39 m is eave-like.
Gaps/inference are flagged in held_reason and the match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — see evidence note
for NPS/SHPO source quality per building.

## Judge reviews

# Judge review — 88002079 Chicago, Milwaukee and St. Paul Depot, Montevideo

Scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: hip roof plane/eaves are over-dominant and the enclosed south entrance addition and eave brackets are missing
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent judge (not the sculptor), mn13 tranche; nomination Section 7 + Photos PDF from cache-mn13 (substitute/text-only where noted) compared with render of candidate.gltf (stage-3) and sculpt.py specification. Local only; sculpt.py not edited.

One-story clapboard standard-plan depot with hipped roof, trackside bay window, red brick platform, ridge cresting remnant, chimney and regular sash rhythm matches Section 7/photo; Overture name 'Milwaukee Road Heritage Center' and elongated footprint support identity with clear margin. Regression/detail: stage-3 = candidate; windows regular, cresting is a simple ridge bar, no signage modelled.
