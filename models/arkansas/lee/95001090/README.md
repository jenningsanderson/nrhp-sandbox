---
nrhp_ref: '95001090'
name: Lee County Courthouse
state: arkansas
county: lee
city: Marianna
address: 15 E. Chestnut St.
gers_id: aad6a852-1858-4b0e-baca-1d2a9574431d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.75698522
lat: 34.77479958
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001090
sculpt: sculpt.py
anchor:
  lon: -90.75698522
  lat: 34.77479958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000004df0f21975b056c01c391ca732634140b8b7b64b76b056c0a5ee14bc32634140acc4e17176b056c090204bd52c63414029fdce4076b056c03c22f0d12c634140059a194776b056c01f99b3e32b634140825fd9bb75b056c0ba5d79da2b63414011d5a59075b056c0fb1ef5d72b63414071c6d56d75b056c03de070d52b634140881fad7b75b056c0d3ed36b929634140f420f3b773b056c0503d2d9a296341401ea0a0b973b056c0cd5e1157296341404839f30673b056c015257c4a296341404853985272b056c05cebe63d296341404f2d115e71b056c0bbf31f2d296341406111685570b056c0f17cab1a296341403892ba5370b056c0df9bf05c29634140867a55c26eb056c0afe941412963414003e154b56eb056c02beb483f2b634140a4ada5db6db056c0b4722f302b634140c8105bd56db056c0a277cf262c6341406fc8f5a56db056c04f7974232c634140e6fbf37e6db056c02ebeb21c326341405bc4c1ef70b056c00aa0185932634140d23cdbfe70b056c0ff8705083063414036fc130173b056c06af6402b30634140bf83faf172b056c0f28b5c81326341404df0f21975b056c01c391ca732634140
  bbox:
  - -90.7572293
  - 34.7746919
  - -90.7566831
  - 34.7749858
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001090 — Lee County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1936 two-story yellow-brick/limestone Classical Revival courthouse, flat tar roof raised panelled parapet with paterae, projecting central south bay with 3 segmental entrance arches in limestone, in-antis Ionic portico/balcony above, 8/8 windows in two bays each side with pilasters above and limestone first story, identical E/W elevations (2 windows/story), 1965 one-story rear additions and 1936 two-story jail to east, rear chimney. Section 7 read; text-led.
NPS Photos PDF fetched cache-first is a 1.9KB placeholder PNG (not digitized as separate photos); nomination Text PDF Section 7 read, photo pages in Text PDF viewed where noted. Mapillary not used.

## Match decision

aad6a852 score 60.9, dist 4.1m, name-sim 1.00 'Lee County Courthouse', 1324.2m2 complex footprint incl rear additions+jail (modelled as secondary masses). Identity confident, footprint complex.
Chosen GERS `aad6a852-1858-4b0e-baca-1d2a9574431d` v4, score 60.9, dist 4.1 m, area 1324.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-90.75698522, 34.77479958), never the NRHP point (-90.75711543799997, 34.77467137200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 49.2×31.1 m frame (u at 87.6°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled.

Heights eave 8.6 m / total 9.3 m from story count and text/photo proportion.
Palette wall [0.74, 0.62, 0.42, 1] roof [0.32, 0.32, 0.33, 1] accent [0.84, 0.8, 0.72, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — lee/95001090

Independent judge: separate agent e367586c-dea9-4e73-bcf1-fa9544d30c95 (not the sculptor). Evidence: nomination Section 7 text from cache-lee-madison, Text-PDF photo pages where rendered (Photos PDFs are placeholders), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py/README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: complex footprint including 1965 rear additions and 1936 jail is reduced to crude secondary blocks with an open courtyard gap; main-block limestone first story and panelled parapet with paterae are not modelled
footprintProblem: complex

Two-story yellow-brick main block, projecting central bay with three segmental arches, in-antis Ionic columns/balcony, two bays each side, pilasters and rear chimney are present. Side elevations approximate the identical E/W two-window rhythm. Parapet is a plain slab, first-story limestone is only a band, additions/jail fenestration is invented-generic. Identity: confident by name (score 60.9), footprint complex.

Regression/detail check: stage-1 to stage-3 comparison shows no window-regularity regression (openings remain regular rectangles); silhouette details checked against Section 7/photos — chimneys, dormers, signage/inscription bands, balconies, turret/finial and porch forms as noted above; complexity added beyond evidence is flagged in the critique where present. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
