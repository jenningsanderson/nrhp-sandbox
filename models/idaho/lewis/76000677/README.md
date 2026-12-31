---
nrhp_ref: '76000677'
name: St. Joseph's Mission
state: idaho
county: lewis
city: Culdesac
address: S of Culdesac off U.S. 95
gers_id: d6973bf0-fd0c-4d63-91dd-a513b5269272
overture_version: 4
status: finished
held_reason: null
lon: -116.710154717
lat: 46.3146485
eave_height_m: 4.5
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000677
sculpt: sculpt.py
anchor:
  lon: -116.710154717
  lat: 46.3146485
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d8e20973712d5dc02f7480bb47284740943df83f762d5dc017d68d77472847409a42e735762d5dc06b0833124628474055ea48e4712d5dc0dca96f4f46284740aeed92dd712d5dc0d15d1267452847406d8bd761712d5dc0775ac86d45284740d8e20973712d5dc02f7480bb47284740
  bbox:
  - -116.7103424
  - 46.314618
  - -116.7100453
  - 46.3146891
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-small
---

# 76000677 — St. Joseph's Mission

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; ML nave width narrower than 26ft nomination, rooted in footprint. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1874 wood-frame horizontal lap siding church original sanctuary 60x26ft longitudinal peak roof lean-to sacristy rear, 1904 nave extension bell tower incorporated new front choir loft, stone perimeter foundation, paired gothic front windows central door, stained glass choir windows, concrete front porch/steps 1955. Photo 1 viewed: white church steep gable, square tower with pyramidal spire cross, paired lancet windows, side lancets.

## Match decision

Corrected rematch score36.3 dist3.7m area113.2m2 22.8x7.9m long nave+tower footprint matching 60ft+extension; second candidate 24.4m rejected. Original candidates ~350m away (matcher bug) rejected.
Chosen GERS `d6973bf0-fd0c-4d63-91dd-a513b5269272` v4, corrected score 36.3, dist 3.7 m,
area 113.2 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.710154717, 46.314648500), never the NRHP point
(-116.71037460299999, 46.31470593300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.8×7.9 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.5 m / total 7.6 m from nomination form, stories and
photo proportion (Overture height 3.0811386108398438). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Judge reviews

# Judge review — 76000677 St. Joseph's Mission

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: ML nave narrower than the 26 ft nomination width (footprint 113.2 m2 vs 60x26 ft original sanctuary alone) and spire is squat vs the photo's steep pyramidal spire
footprintProblem: too-small

Rematch dist 3.7 m score 36.3, nearest by margin. White lap-siding church, incorporated front bell tower with cross, paired gothic front windows, side lancets, lean-to sacristy and front porch/steps match photo strongly; identity and silhouette pass despite narrow rooting.
