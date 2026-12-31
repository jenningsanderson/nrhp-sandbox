---
nrhp_ref: 03000925
name: Freewill Baptist Church--Peoples Baptist Church--New Hope Church
state: new-hampshire
county: rockingham
city: Portsmouth
address: 45 Pearl St.
gers_id: 768257f0-5eff-48fe-a76a-eee98a12fdcb
overture_version: 2
status: finished
lon: -70.763158725
lat: 43.075602825000004
eave_height_m: 8.5
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000925
sculpt: sculpt.py
anchor:
  lon: -70.763158725
  lat: 43.075602825000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000021336145d7b051c023a30392b0894540eace13cfd9b051c0b9e4130dad894540df4037ead7b051c04ad97d22aa8945404b451960d5b051c0485744a8ad89454021336145d7b051c023a30392b0894540
  bbox:
  - -70.763294
  - 43.0755046
  - -70.7630234
  - 43.075701
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 03000925 — Freewill Baptist Church--Peoples Baptist Church--New Hope Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Pearl Street Church 1857/1868 Italianate: uniform rectangle 40'6x60', eave 28ft gable peak 45ft, clapboard timber frame on rubble stone, west front 3 symmetrical bays, north/south sides 3 regularly spaced tall arched bays (short ground + tall second story), wide overhanging eaves, asphalt gable, large square two-stage belfry at western roof end on tall plinth with pilasters, round-arch belfry openings hood moldings, octagonal spire ball finial, front door sidelights/fanlight, cinder-block chimney south wall (later). Photos viewed.

## Match decision

Identity: confident. Top 768257f0 score56.0 dist9.0m area233.2 name 'The Pearl' 17.3x13.6m vs nomination 18.3x12.3m - confident; name is converted church. Rejected 2f825acf 94.6m2 house at 1.4m (adjacent dwelling, too small for 40x60 church), 876c8c0b apartments north.
Chosen GERS `768257f0-5eff-48fe-a76a-eee98a12fdcb` v2, score 56.0, dist 9.0 m,
area 233.2 m². Anchor = footprint ring vertex-mean
(-70.763158725, 43.075602825000004), never the NRHP point (-70.76300201899994, 43.07551508700004).

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof forms per nomination (frame u at 43°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/belfry/dormers as documented.

Eave 8.5m (28ft) / gable 13.7m (45ft) verbatim nomination; spire to 22.4 above total_height field (gable). Unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 03000925 Freewill Baptist Church--Peoples Baptist Church--New Hope Church
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: South cinder-block chimney renders as a thin black pole detached from the wall; thicken/attach it and add openings to the belfry plinth stage.
footprintProblem: none
Documented 28 ft eave / 45 ft gable heights are used verbatim and the uniform rectangular church massing fits the named footprint.
Three regularly spaced side bays with short ground and tall arched second-story windows, plus the symmetrical 3-bay west front, match Section 7.
Two-stage square belfry with arched openings, octagonal spire and ball finial give the correct silhouette from the photo.
Wall color is tan rather than white clapboard and the belfry lower stage is blank, but these are minor.
