---
nrhp_ref: '93000306'
name: San Pedro Chapel
state: arizona
county: pima
city: Tucson
address: 5230 E. Ft. Lowell Rd.
gers_id: b01dadf0-2220-4a3c-a297-0fbf409cfa10
overture_version: 2
status: held
held_reason: 'identity_held: named-footprint reassignment'
lon: -110.8809024
lat: 32.2607248
eave_height_m: 4.3
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000306.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000306.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000306
sculpt: sculpt.py
anchor:
  lon: -110.8809024
  lat: 32.2607248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000076feedb25fb85bc0691cea7761214040e0ab0c9961b85bc093c9a99d612140406f7dfdb561b85bc02a255f645d21404005d0decf5fb85bc000789f3e5d21404076feedb25fb85bc0691cea7761214040
  bbox:
  - -110.8809638
  - 32.2606581
  - -110.880841
  - 32.2607915
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity_held: named-footprint reassignment'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000306 — San Pedro Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. 1931 Mission Revival adobe chapel, cream stucco, 28x48ft, north main facade with curvilinear parapet surmounted by simple arched bell tower with bell, wooden double doors, arched niches flanking entry, small front windows, three casement windows each east/west wall, plain south rear, red tile gabled roof, three entry steps.

## Match decision

REJECTED point-in 296.4m2 neighbour (not chapel scale); chosen named San Pedro Chapel footprint area 155.8m2 dist 59.5m, length 14.7m = documented 48ft; identity_held reassignment by name/size, modelled 8.5m documented width centred in footprint. Chosen GERS `b01dadf0-2220-4a3c-a297-0fbf409cfa10` v2, score 25.0, dist 59.5 m,
area 155.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.8809024, 32.2607248), never the NRHP point (-110.88035432399994, 32.261130078000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.5×14.6 m modelled block on footprint axes
   (u at 0°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

Palette wall [0.9, 0.85, 0.74, 1] / roof [0.62, 0.3, 0.17, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 4.3 m / total 7.0 m — Eave 4.3m/total 7.0m incl. bell tower, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 93000306 San Pedro Chapel

Scores: 4/4/3.5/4/3 = 3.70
Verdict: PASS
Largest discrepancy: curvilinear facade parapet is stepped panels and the arched bell tower is small relative to the facade
footprintProblem: none

## Critique
Named-footprint reassignment (length = documented 48 ft) capped at footprint 3. Cream stucco chapel, red tile gable, north facade with double doors, flanking niches/small windows, three casements each side, plain rear, bell in arched tower and entry steps match Section 7/photo. Mission parapet stepping is the main silhouette defect.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: openings regular, dark glass; bowties painter-sort. Gable intact, steps attached; no unevidenced chimney/dormer/signage. Bell/tower legible, palette documented.
