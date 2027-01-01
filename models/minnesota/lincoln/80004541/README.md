---
nrhp_ref: '80004541'
name: Lincoln County Courthouse and Jail
state: minnesota
county: lincoln
city: Ivanhoe
address: 319 N. Rebecca St.
gers_id: 6612dc35-6351-42d1-8c06-746a4996d5ba
overture_version: 1
status: finished
held_reason: null
lon: -96.25216018
lat: 44.46279049
eave_height_m: 13.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004541.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004541.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004541
sculpt: sculpt.py
anchor:
  lon: -96.25216018
  lat: 44.46279049
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000b3d6ab23221058c07f57ba71413b464064a021d2251058c0734ddc85413b4640bdba74dd251058c0ecb7c02f3f3b4640a530ef71261058c05dfdd8243f3b4640c993a46b261058c095980c6c3a3b464076dd00d8251058c089601c5c3a3b4640871ae0dd251058c0c0db72e4373b464000b90e1f221058c09029c4c8373b4640427a8a1c221058c08f650b523a3b464042d94a9e211058c0ee9b56653a3b4640665309aa211058c01158946d3b3b464001d3b36a211058c0054eb6813b3b46405ad6fd63211058c0c8cd70033e3b46403ceb64ba211058c07bd404f63d3b46407eace0b7211058c0fdc68d113f3b4640e35a481b221058c015095c0d3f3b4640b3d6ab23221058c07f57ba71413b4640
  bbox:
  - -96.2523465
  - 44.4626399
  - -96.252038
  - 44.4629371
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: mn14 50b89f2e
  judge_agent: mn14 judge 0c88e5df (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004541 — Lincoln County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1919 three-story Bedford limestone Neo-Classical courthouse, rectangular, symmetrical facades, first story striated bands high base, upper floors bays divided by two-story pilasters, wide frieze dentilated projecting cornice, stone parapet, central two-story projecting Ionic portico front, pediment oculus/bulls-eye surmounted by eagle, low dome over central atrium, paired corner columns. Jail (1904 red brick, dormered hip, 3-story crenelated tower) west on block - separate building, not in matched footprint. Photos courthouse front/side + jail viewed.

## Match decision

Chosen GERS `6612dc35-6351-42d1-8c06-746a4996d5ba` v1, score 50.7, dist 7.8 m,
area 684.5 m², sources OpenStreetMap. score 50.7 name-sim 'Lincoln County Court', dist 7.8m, area 684m2, margin 21.0; footprint 24.5x32.9m is courthouse only (jail west excluded) - complex flagged, matched building only modelled.
Anchor = footprint ring vertex-mean (-96.25216018, 44.46279049), never the NRHP point [-96.25240926699996, 44.46264242600006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.5×32.9 m frame (u at -1.2°),
   roof/massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: trim/bands, porch/balcony/portico, chimneys, signs as documented
   (Stage 3); lettering not modelled.

Palette wall [0.82, 0.78, 0.7, 1] / roof [0.55, 0.53, 0.5, 1] / accent [0.35, 0.38, 0.42, 1],
texture stone. Heights eave 13.2 m / total 14.6 m
from nomination + photo proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 80004541 Lincoln County Courthouse and Jail

Independent judge (mn14 retry2), not the sculptor. Local only; sculpt.py not edited.

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: 1904 jail/sheriff residence west on the block is absent (matched footprint is courthouse only); pediment eagle not modelled and low dome reads small/sunk in the render
footprintProblem: one-of-several

Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

## Critique
Nomination Section 7 + Photos (courthouse front/side, jail, courtroom) in cache-mn14; candidate render viewed. Three-story limestone block, striated high base, regular upper bays divided by pilasters, dentilated cornice/parapet and central two-story Ionic portico with pediment and oculus all read against the photos; window regularity is good, no regression-type irregular openings. Silhouette check: dome is present but undersized/sunk, eagle finial absent (statue-vs-spire class detail missing, noted not invented). Footprint fits the courthouse itself well (score 50.7, name match); the jail is a separate building outside the footprint, hence one-of-several rather than a footprint failure.

## Regression/detail check
Stage-3 candidate compared with nomination text/photos: window regularity and bay rhythm checked per elevation; silhouette details (tower/finial, dormers, chimneys, signage, balcony/portico, dome/eagle where documented) verified against evidence above; no complexity added without evidence was credited, and absent lettering/pattern detail is recorded as a discrepancy rather than assumed present.
