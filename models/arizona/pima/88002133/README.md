---
nrhp_ref: '88002133'
name: Ronstadt--Sims Adobe Warehouse
state: arizona
county: pima
city: Tucson
address: 911 N. 13th Ave.
gers_id: 67419f44-30e1-4a3c-a794-4fde537b5d15
overture_version: 2
status: finished
held_reason: null
lon: -110.97945006
lat: 32.22453624
eave_height_m: 5.5
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002133
sculpt: sculpt.py
anchor:
  lon: -110.97945006
  lat: 32.22453624
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000aa4f28fab2be5bc05af9c0e9b81c4040638621cdb3be5bc091d03bbab61c40400b1c1a60b0be5bc0bcd12236b31c404041bf4a99afbe5bc0d9f80269b51c40408e2be400b0be5bc00202e7d6b51c4040f58c333cacbe5bc086032159c01c404019d9df23acbe5bc05c566133c01c4040f0a1e991abbe5bc055794ceec11c4040b9b601e9acbe5bc01f8e6445c31c40408f34b8adadbe5bc0a9633a19c11c40405f4ebffaaebe5bc0797d4166c21c4040fa57a027afbe5bc0d2c842cfc11c40401ea44c0fafbe5bc04a134abac11c4040712cde7eafbe5bc0fda94c8cc01c4040f30afac1afbe5bc0a90716d1c01c4040dcf63deaafbe5bc0d9017c5cc01c40407d64ce8eafbe5bc0fdf103fcbf1c4040bdbdb55db2be5bc0d18b7f44b81c4040aa4f28fab2be5bc05af9c0e9b81c4040
  bbox:
  - -110.9797242
  - 32.2242191
  - -110.9792218
  - 32.2247092
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 88002133 — Ronstadt--Sims Adobe Warehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1920 L-shaped adobe warehouse approx 9000sqft, 18ft walls, main gabled roof on long-span timber Howe trusses, 1950 shed-roof wing, closed loading door east side still visible, small office window in facade, replastered adobe, concrete foundation.

## Match decision

score 90.0 point-in-footprint area 905.9m2; diagonal L footprint along railroad corridor, modelled main gable + shed wing within it. Chosen GERS `67419f44-30e1-4a3c-a794-4fde537b5d15` v2, score 90.0, dist 0.0 m,
area 905.9 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.97945006, 32.22453624), never the NRHP point (-110.97963460399995, 32.22428714600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 42×19 m modelled block on footprint axes
   (u at 59°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.84, 0.76, 0.62, 1] / roof [0.45, 0.44, 0.42, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 5.5 m / total 8.3 m — Eave 5.5m (18ft documented)/total 8.3m gable ridge, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 88002133 Ronstadt--Sims Adobe Warehouse

Scores: 3.5/3.5/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: L-plan is weak: shed-roof wing is a shallow 15x3 m strip, so the diagonal L footprint reads mostly as one long gabled rectangle
footprintProblem: none

## Critique
Point-in-footprint, 18 ft walls, long gabled main range, small office window, sparse high windows, loading door and replastered-adobe palette match evidence. Defining warehouse scale/silhouette is legible in both views. Shed wing and closed east loading door are under-modelled; vigas protrude as scallops at the eave.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: openings sparse but regular/documented, dark glass; bowties minimal/painter-sort. No unevidenced chimney/dormer/signage; gable intact, shed wing roofed and attached.
