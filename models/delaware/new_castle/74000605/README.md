---
nrhp_ref: '74000605'
name: Old Town Hall
state: delaware
county: new_castle
city: Wilmington
address: 512 Market St.
gers_id: 0155765c-7f10-4213-969c-edc88d4e51ef
overture_version: 1
status: finished
lon: -75.55013022222222
lat: 39.741563633333335
eave_height_m: 8.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000605
anchor:
  lon: -75.55013022222222
  lat: 39.741563633333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006227614b34e352c0d434de0cedde434097d52ab036e352c0e5f5bb0befde43405afc5c2338e352c0469ad3c0eade43401411b4b835e352c0d0cbcddce8de434026db656435e352c071d701c6e9de4340e5057d8e34e352c08ed60748eade4340031f285c34e352c028af3a17ebde4340e5057d8e34e352c063ad461becde43406227614b34e352c0d434de0cedde4340
  bbox:
  - -75.5503014
  - 39.7414814
  - -75.5500668
  - 39.7416701
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 74000605 — Old Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'large two-story brick building in late-Georgian, early-Federal style'; 'roof is surmounted by a large octagonal cupola; a wooden Balustrade runs the entire width of the rooftop'; 'pediment which sets off the middle three bays ... has a large clock face set into it'; 'first and second stories are separated on the facade by a thin band of marble belting'; 'Windows mark each of the five bays of the facade. Those on the first floor are enclosed in arched openings; and those on the second floor are rectangular'; 'back of the building has a half-octagonal bow extending outward'; 'gently sloping roof ends in a slightly bowed flat on which sits the cupola'; 'small brick room added to the southeast corner' (not in footprint, not modelled). Photo p.1 viewed: five-bay brick front, clock pediment, rooftop balustrade, arched cupola openings under dome.

## Match decision

Top candidate chosen: exact Overture name 'Old Town Hall', score 41.5 (>=34), dist 23.5 m, area 250.8 m2, 2 floors. Nearer candidates rejected by name/use: 'The Quoin Hotel' (8.2 m, 651 m2, 4 floors) and 'Cook-Simms House' (11.9 m, 66 m2) are neighbours, not the five-bay town hall; the chosen footprint's half-octagonal bow matches Section 7 exactly. Identity confident.

Chosen GERS 0155765c-7f10-4213-969c-edc88d4e51ef v1, score 41.5, dist 23.5 m,
area 250.8 m2, Overture height None, name 'Old Town Hall',
evidence ['dist 23.5m', "name-sim 1.00 'Old Town Hall'"]. NRHP point [-75.55051189999995, 39.74168152300007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.55013022222222, 39.741563633333335), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main block u-7.2..9.2 v-11.7..2.5 (front v=-11.7, five bays), half-octagonal rear bow prism, low hip roof to flat, clock pediment over middle three bays, rooftop balustrade rails, octagonal cupola with arched openings and dome, end chimneys, marble belt/cornice bands.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 8.2 m, total 14.4 m. Two-story eave 8.2 m, low roof to 10.2 m, octagonal cupola dome/finial to 14.4 m from Photo p.1 proportions; Overture height null.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge review — 74000605 Old Town Hall (tranche NJ10, separate critical judge)

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Rooftop balustrade is only two short side rails instead of running the entire rooftop width, and the hip roof reads too pyramidal versus the gently sloping roof to a bowed flat.
footprintProblem: none

Identity confidence: high — exact Overture name match and the footprint's half-octagonal rear bow matches Section 7; nearer named neighbours were correctly rejected.

Justification: Massing/roof 3.5 — two-story block, rear bow, low roof, clock pediment over the middle three bays and octagonal cupola are all present, but the roof planes are heavier than the photo's gentle slope and the balustrade is incomplete. Openings/bays 4.0 — five-bay facade with arched first-floor and rectangular second-floor windows and central arched door matches text/photo, regular rhythm, plausible side bays. Features 3.5 — clock disc, marble belt/cornice bands, cupola arched openings, dome/finial and end chimneys present; chimneys are not at the balustrade ends as described. Materials/color 3.5 — brick texture/red-brown palette with pale trim and dark roof is right in kind (render ignores wall texture). Footprint fit 4.0 — bow and proportions root the model well; small southeast room correctly omitted as outside footprint.
