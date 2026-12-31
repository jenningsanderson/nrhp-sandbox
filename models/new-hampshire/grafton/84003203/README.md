---
nrhp_ref: 84003203
name: Trinity Church
state: new-hampshire
county: grafton
city: Plymouth
address: E of Plymouth on NH 175
gers_id: dce16d6a-f142-4061-b2d4-24b1eab65b82
overture_version: 1
status: finished
held_reason: null
lon: -71.669636425
lat: 43.7568766
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003203.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003203.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003203
sculpt: sculpt.py
anchor:
  lon: -71.669636425
  lat: 43.7568766
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ae6eab0fdaea51c09919ec3ce0e045400da5f622daea51c01bd82ac1e2e0454000a94d9cdcea51c05d3d8276e2e045401ed9017cdcea51c01008cfdfdfe04540ae6eab0fdaea51c09919ec3ce0e04540
  bbox:
  - -71.669715
  - 43.7568321
  - -71.6695594
  - 43.75692
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: f02b1aae-c546-4ccd-aca2-5963ea2f68d9
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003203 — Trinity Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: identity confident; vestibule/pulpit extend beyond OSM main-block footprint; awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

One-story wood church: gable main block 28x36ft, hip vestibule 8.5x8ft west gable, shed pulpit projection 7.5x6ft east gable displaced north; granite foundation, clapboards, cornerboards, asphalt roof; 3 high 12/12 sash with louvred shutters each long side, vestibule south entry door/granite steps, north 12/12 window, gable-end 12/12 windows flanking projections + attic louvers, pulpit east 6/6 window. Photo 1 (west+south) viewed.

## Match decision

Chosen GERS `dce16d6a-f142-4061-b2d4-24b1eab65b82` v1, score 38.8, dist 26.2 m,
area 104.1 m², sources OpenStreetMap. Confident: exact name 'Trinity Church', score 38.8, 26.2m, 104.1m2 OSM footprint = main block (12.3x8.7m vs 36x28ft+eaves); vestibule/pulpit projections modelled just beyond footprint ends as documented, flagged. Others 228m+ rejected.
Anchor = footprint ring vertex-mean (-71.669636425, 43.7568766), never the NRHP point
(-71.66924497299993, 43.75678125600007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 5.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 6.8 m. Eave 3.6m/ridge 6.8m from one-story form + Photo 1 proportion; no Overture height.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 84003203 Trinity Church
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: Vestibule/pulpit projections extend beyond the main-block footprint; footprint is too small for the whole church.
footprintProblem: too-small
28x36ft gable main block, west hip vestibule and east shed pulpit displaced north are correct.
Three high shuttered sash per side, gable windows and attic louvers follow Section 7.
White clapboard, granite foundation band and asphalt roof palette fit.
Exact-name footprint covers main block only, hence too-small for projections.
