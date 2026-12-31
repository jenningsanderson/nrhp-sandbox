---
nrhp_ref: '87002219'
name: Harvey Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 408 W. Coal Ave.
gers_id: 2992609b-b819-4525-bce7-359d0542970d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.74553835
lat: 35.5266219
eave_height_m: 8.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002219.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002219.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002219
sculpt: sculpt.py
anchor:
  lon: -108.74553835
  lat: 35.5266219
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b592b135b62f5bc0e1e533ea6bc3414066039fd5b82f5bc076ab425e6ac3414043024697b72f5bc09df529c764c34140929158f7b42f5bc007301b5366c34140b592b135b62f5bc0e1e533ea6bc34140
  bbox:
  - -108.7456564
  - 35.526513
  - -108.7454203
  - 35.5267308
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002219 — Harvey Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1928 two-story flat-roof Decorative Brick facade/Stone Commercial side walls, blond brick stepped dentil parapet, five evenly spaced upper front windows segmental arches, storefront below, entry up four steps east end, stone side walls evenly spaced 1/1 windows, brick chimney NE corner. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `2992609b-b819-4525-bce7-359d0542970d` v1, score 33.3, dist 6.7 m,
area 315.7 m², sources OpenStreetMap, Overture name None.
reassigned: nearest 105m2 fragment (2.8m) too small for 5-bay hotel; 'Old Hotel' 668m2 at 17.4m likely merged; chosen 316m2 footprint 6.7m from point fits front/side proportions - provisional.
Anchor = footprint ring vertex-mean (-108.74553835, 35.5266219), never the NRHP point
(-108.74567044099996, 35.52654947600007).
Footprint problem: three overlapping candidate footprints; identity provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×20 m main block on footprint axes
   (u at -160°, front at +v, centre offset 1.5,2.0), roof flat, plus documented wings/towers where present.
2. Openings/features: 5 front bays, 6 side bays, 2 floor(s), arch openings, door at t=0.88.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: single storefront + raised east entry with steps/canopy replacing four bays, HOTEL blade sign with letter bars/bracket, stone side-wall overlays, stepped dentil parapet. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
HOTEL blade sign moved to east end clear of upper windows, blond brick via baseColorFactor+brick texture; identity/offset provisional unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
