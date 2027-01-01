---
nrhp_ref: '88003005'
name: Sargent, Homer E., House
state: minnesota
county: becker
city: Detroit Lakes
address: 1036 Lake Ave.
gers_id: 1ee46c7f-ac59-4a0a-afca-5c328cd70189
gers_ids:
- 1ee46c7f-ac59-4a0a-afca-5c328cd70189
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 23.2m'
lon: -95.84726675
lat: 46.8148859
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003005
sculpt: sculpt.py
anchor:
  lon: -95.84726675
  lat: 46.8148859
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004edb752538f657c054e9825550684740112a82493bf657c02a0eb10b506847402f432d173bf657c0628f3f074c6847406cf420f337f657c08c6a11514c6847404edb752538f657c054e9825550684740
  bbox:
  - -95.8473686
  - 46.8148202
  - -95.8471649
  - 46.8149516
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 23.2m'
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003005 — Sargent, Homer E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1885 2.5-story woodframe Queen Anne, weatherboard, wood-shingle gable roofs, east primary gable facade to Lake Ave with veranda+balustrade wrapping east and half of south, SE pediment/scroll brackets/fluted columns, recessed double doors at right, paired 1/1 first floor, bow window 4x1/1 second, pediment 1/1 semicircular sash + jigsaw panel, six-sided NE turret with pyramidal roof (c.1900), south full-height gable projection + oriel, clipped west rear gable, north entrance + paired windows. Barn/ice house behind (west) contributing, not modelled. Photo looking NW viewed.

## Match decision

Assumptive nearest <=25m: chosen GERS score 16.8, dist 23.2m, area 200.4m2, margin 4.4 over 118.3m2 west candidate (rejected as house: behind/west position fits contributing barn; house faces east at front of deep lot). identity_held.
Anchor = footprint ring vertex-mean (-95.84726675, 46.81488590), never the NRHP point [-95.84757022299999, 46.81509901100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5x14.5 m frame (u at 0°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 7.4 m / total 10.6 m from story count, nomination dimensions and photo proportion.
Palette wall [0.88, 0.85, 0.78, 1] roof [0.36, 0.32, 0.3, 1] accent [0.55, 0.48, 0.4, 1] texture wood, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 88003005 Sargent, Homer E., House

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/3.0/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: assumptive 23.2 m match to a plain rectangular footprint for a modified-plan house; identity/footprint not verified and barn/ice house omitted
footprintProblem: unsure-match

Massing/roof: 2.5-story east-gable house, south full-height gable projection, NE six-sided turret with pyramidal roof and east/south veranda match photos; west rear gable is not clipped and turret is oversized. Openings/bays: east door/paired/bow/pediment arrangement is suggested but the four-sash bow is a flat wide window, north upper count is short, and south oriel is missing. Features: veranda columns/rail and chimney present; scroll brackets, dentils, jigsaw panel, fluted columns and pediment side lights absent. Materials/color: pale weatherboard and dark wood-shingle roof correct. Footprint fit: nearest-footprint assumption with the west candidate assigned to the barn; rectangle does not capture porch/turret plan.

Regression/detail check: Stage-3 veranda/chimney/band keep openings regular and turret silhouette is correct in kind; no invented dormers/signage, but detail pass confirms bow/oriel/clipped-gable omissions.
