---
nrhp_ref: '85001764'
name: Big Stone County Courthouse
state: minnesota
county: big_stone
city: Ortonville
address: 20 2nd St., SE
gers_id: 7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.4444342
lat: 45.30461288
eave_height_m: 10.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001764.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001764.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001764
sculpt: sculpt.py
anchor:
  lon: -96.4444342
  lat: 45.30461288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000005b4ef85b711c58c0586da3a602a74640d6bf907a741c58c06bb6f292ffa64640542cc8e0721c58c03d10b45dfca646404ffffe39711c58c075779d0df9a64640d48d661b6e1c58c0612e4e21fca646405b4ef85b711c58c0586da3a602a74640
  bbox:
  - -96.4446093
  - 45.3044755
  - -96.4442204
  - 45.3047684
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001764 — Big Stone County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1902 courthouse, light-brown pressed brick, rockfaced Ortonville granite trim, slate hipped roof with projecting gables N/W/S, five-bay main facade, projecting central two-story entrance bay with large granite arch, name/date panel, trio of narrow windows, modillion cornice, polygonal staircase bay, tall exterior chimney south. Photos viewed.

## Match decision

Chosen GERS `7a93c033-bdbf-4b77-974d-8b7ac6fd1bd6` v3, score 54.4, dist 10.6 m,
area 493.2 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 10.6m', "name-sim 1.00 'Big Stone County Courthouse'"].
awaiting judge. Anchor = footprint ring vertex-mean (-96.44443420, 45.30461288), never the NRHP point [-96.44417253799998, 45.30447646300007].

## Model / stages / palette / heights

1. Massing: footprint-frame bounds u -12..12, v -10..10 m at 35°, roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps, signs/crosses as documented; lettering not modelled.

Palette wall [0.68, 0.52, 0.38, 1], roof [0.32, 0.36, 0.42, 1], accent [0.78, 0.72, 0.64, 1], texture brick.
Heights eave 10.5 m / total 14.5 m. Eave 10.5m/total 14.5m (chimney/flagpole above) from photo proportion, 2 stories over raised basement; Overture height 9.8m not used as total.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001764 Big Stone County Courthouse

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.0/3.0/3.5/4.0 = 3.4
Verdict: HELD
Largest discrepancy: only the front projecting gable is modelled; the documented projecting gables on the other elevations and the polygonal staircase bay's roof/openings are missing, leaving a plain hipped block from most angles
footprintProblem: none

Massing/roof: 24x20 m hipped block, central projecting entrance bay/gable and tall chimney match the photo scale; side/rear gables absent. Openings/bays: five-bay front rhythm, granite arch entrance and trio of narrow upper windows present, but three full-height window rows overstate the raised-basement-plus-two-story facade and side/rear rows are generic. Features: modillion-cornice band, name/date panel (unlettered), steps and flagpole present; staircase prism is blank. Materials/color: light-brown pressed brick, slate-blue hip roof and granite trim correct. Footprint fit: named footprint, score 54.4/dist 10.6 m, 493.2 m2 against a 480 m2 modelled rectangle.

Regression/detail check: stage-3 cornice/panel/chimney/steps keep windows regular; no dormers invented, flagpole is correctly a thin pole, chimney silhouette present though placed at the rear corner.
