---
nrhp_ref: 03001028
name: McCord-Brady Company
state: wyoming
county: Laramie
city: Cheyenne
address: 1506 Thomes Ave.
gers_id: c21ed16d-6165-4908-8b03-0a95880f79db
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: candidate c21ed16d v2 named Asher Building, point-in-footprint
  (score 90), 1068.4 m2, height 6.37 m, OSM+Microsoft ML; uv bbox 48.3x26.7 m = main
  39.4x26.7 m (dock-inclusive vs documented 120x88 ft) + west addition protrusion
lon: -104.8187162
lat: 41.1306461
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001028
sculpt: sculpt.py
anchor:
  lon: -104.8187162
  lat: 41.1306461
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b0000001ef9838167345ac0be70427cbb9044403c9f01f566345ac0d18547d1b990444065e7c82569345ac01f57d92db89044407d9f60b568345ac07fc16ed8b69044408af72d8466345ac0c5afb37cb8904440e9ff667366345ac0ba49b148b890444084aa871e67345ac0c6c958c8b790444019ccbada65345ac021f3b7f3b3904440bedefdf15e345ac08fde701fb99044405db6e74361345ac038dca227c09044401ef9838167345ac0be70427cbb904440
  bbox:
  - -104.8189177
  - 41.1304917
  - -104.818295
  - 41.1308641
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001028 - McCord-Brady Company

Bespoke `sculpt.py` (no arguments; writes `rounds/stage-1..2.gltf` and `candidate.gltf` == `rounds/stage-3.gltf`, sha256-verified). NPS Text+Photos fetched paced (no 429) to shared Wyoming cache 2026-12-31; Section 7 read, photos viewed. Rendered `render.png` with `pipeline/manual/render_fit.py` and visually compared. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE untouched (coordinator's). Status **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)
Two-story flat-roofed dark-red common-bond brick warehouse (1914-15), documented 88 ft N-S x 120 ft E-W, concrete-block foundation/full basement, tar-and-gravel roof, brick pilasters, cement-capped parapets east/south, corbeled cornices defining painted Asher-Wyoming signboard areas (abstracted pale bands, no lettering), stepped west parapet, paired/single 1/1 double-hung windows (south second floor boarded 3/1, modelled pale), narrow high north windows, garage/pedestrian bays east+south, concrete loading docks with rails/steps, one-story panelled west additions in the footprint protrusion, freight-elevator cupola. Photos: SE corner, south facade, SW/west side.
## Stages
1 Massing: main block+parapets/stepped west parapet, west additions, cupola, docks. 2 Openings: south 9 bays, east 6 bays, north high windows/rear doors, steps/rails. 3 Materials: pilasters, signboard bands, cement cap, stone sills, panel seams. Render SE viewed vs nomination SE photo: massing, boarded upper south windows, docks and sign band read; brick texture carries dark-red colour.
## Gaps
Sign lettering abstracted; ramp simplified to steps/rails; addition split (1966 shed vs 1989 gable) merged into the single footprint protrusion. No Mapillary needed.

## Judge reviews

# Judge review — 03001028 McCord-Brady Company

Independent stage-3 judge (did not sculpt this model), 2026-12-31.
Evidence re-read/seen by judge: NPS nomination Text Section 7 and Photos
(SE corner, south, SW/west), fetched paced (no 429, no Overpass), plus
`render.png` (SE view) and README/sculpt.py. Identity: McCord-Brady
Company (Cheyenne Winlectric / Asher-Wyoming), 1506 Thomes Ave.,
Cheyenne; GERS `c21ed16d-6165-4908-8b03-0a95880f79db` (named Asher
Building, point-in-footprint). Candidate identity verified:
`candidate.gltf` == `rounds/stage-3.gltf`, sha256
`e94dffb8ab58da437e13c64aea346f7eed655e312737737faa3d9377c9b85847`.

footprintProblem: `none` — uv bbox 48.3x26.7 m is the documented
120x88 ft (36.6x26.8 m) main block plus dock/west-addition protrusion;
no merged or wrong building in the polygon.

Scores: massing/roof 4.0, openings/bays 3.5, features 3.0,
materials/color 3.0, footprint fit 4.0 (mean 3.5)

What reads correctly: two-story flat-roofed dark-red brick warehouse
massing and proportions; regularly spaced pilaster bays on east/south;
pale boarded south second-story windows against dark east upper
windows, matching the SE photo; garage/pedestrian bays and concrete
loading docks with steps on both finished sides; one-story west
additions confined to the footprint protrusion; freight-elevator
cupola on the roof. Window regularity/bay rhythm preserved, no
regression or invented complexity at stage 3.

**Largest discrepancy:** the painted signboard areas are rendered as
pale/cream bands, but in the nomination photos (and Section 7: yellow
and black signs) they are dark bands with light lettering at the
parapet and a second dark band above the first story. The pale band
inverts the building's most recognisable surface feature; the
sculpt.py header even says "dark sign bands" while the stage-3 code
uses the pale `trim` material. Secondary: docks read lower/flatter
than the raised, railed docks and south ramp in the photo, and the
cupola is a flat slab rather than the small wood-frame housing seen
in the photo.

Fixes for next round (stage 4/5, in priority order):
1. Recolour both signboard bands dark (near-black/brown-black field,
   lettering still abstracted) on east and south.
2. Raise dock height and make railings/ramp read at render scale.
3. Give the cupola its small pitched/boxed housing silhouette.

Verdict: **PASS (shipped)** — pass bar mean ≥3.5, no category <3,
footprint fit ≥3; ship-everything: shipped either way, with the
sign-band inversion recorded above for the next round.
