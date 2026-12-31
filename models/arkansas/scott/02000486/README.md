---
nrhp_ref: 02000486
name: Scott City County Jail, (Old)
state: arkansas
county: scott
city: Waldron
address: 125 W. 2nd St.
gers_id: 05341f98-0a06-445f-ae02-b05d03580f78
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.0916918
lat: 34.8992625
eave_height_m: 7.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000486.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000486.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000486
sculpt: sculpt.py
anchor:
  lon: -94.0916918
  lat: 34.8992625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000d75fc0dc8557c0d6ba1e96177341408fa850dddc8557c0c179cc9b1e734140a5b09ccedf8557c0144a157b1e73414016dfabb1df8557c02a8b67751773414000d75fc0dc8557c0d6ba1e9617734140
  bbox:
  - -94.0917851
  - 34.8991534
  - -94.0915986
  - 34.8993716
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000486 — Scott City County Jail, (Old)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1908 two-story block-and-native-stone jail (later WPA library, now museum), continuous stone foundation, flat concrete roof, stone dentil work near roofline, painted exterior. North front: single entry with sidelights, 3/3 double-hung window west, two double-hung windows second story. West: one first-story and one central second-story double-hung. East identical to west with 6/6 windows both stories. South: ribbon of three 6/6 windows plus single near southeast corner, second story ribbon of three plus single. Photos: north, west, south/east elevations viewed in Text PDF; Photos PDF is a placeholder image.

## Match decision

Chosen score 50.2, dist 3.2 m, area 389 m2, name 'Scott County Museum of History' convergence, margin 20.6 over 713 m2 neighbour. 16.4x23.7 m rectangle; text says fundamentally square plan, footprint is rectangular - flagged.
Chosen GERS `05341f98-0a06-445f-ae02-b05d03580f78` v2, score 50.2, dist 3.2 m,
area 389 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.0916918, 34.8992625), never the NRHP point
(-94.09164454799998, 34.89912754300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.4×23.7 m frame (u at -1.5°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 7.6 m / total 8.0 m. Eave 7.6 m/total 8.0 m from two-story form and photo proportion; Overture height 7.95 m corroborates.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/02000486

Scores: 3/4/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: footprint is a 16.4x23.7 m rectangle (389 m2) against the nomination's 'fundamentally square' plan, so the block reads as an oversized warehouse rather than the compact jail
footprintProblem: too-big

Massing/roof: two-storey flat concrete roof correct, but full-rectangle extrusion inherits the oversized footprint. Openings: documented counts per elevation (north entry+window, two above; single windows E/W; south ribbon of three plus single, both floors) are present and regular. Features: dentil band, foundation band and steps present; sidelights not distinct. Materials: painted stone palette/texture and grey flat roof plausible. Footprint: name convergence (Scott County Museum) and 3.2 m distance support identity, but area/shape contradict the square plan - footprint fit demotes below pass bar. Regression/detail: windows stay regular squares, no invented chimney/dormer/signage; silhouette is the problem, not detail.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
