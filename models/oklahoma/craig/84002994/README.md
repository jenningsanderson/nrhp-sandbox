---
nrhp_ref: '84002994'
name: Craig County Courthouse
state: oklahoma
county: craig
city: Vinita
address: 214 W. Canadian Ave.
gers_id: 38a9e6cb-d5e2-4035-8d0b-bf20a6966348
overture_version: 4
status: finished
held_reason: null
lon: -95.1582809
lat: 36.63741393
eave_height_m: 11.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002994
sculpt: sculpt.py
anchor:
  lon: -95.1582809
  lat: 36.63741393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bfcc1c3721ca57c09dcb1eb292514240a2467c821fca57c0327788da915142408cdcd3d51dca57c06f5c6b949a514240dc210f8e23ca57c02c335b689d5142405826b2c524ca57c09b5d521097514240256717c220ca57c049dbf81395514240bfcc1c3721ca57c09dcb1eb292514240
  bbox:
  - -95.1584944
  - 36.6372636
  - -95.158071
  - 36.6376162
publishable: true
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002994 — Craig County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

Three-story red brick rectangular courthouse, central front projection delineated by four large light concrete Doric columns from above first story to entablature, brick pilasters framing central windows, light cornice/water table, central doorway with stone cornice on curved brackets, flat roof with parapet/balustrade, landscaped square. Photo 1 viewed (front facing NW).

## Match decision

Chosen 38a9e6cb score36.2 dist3.8m area812.5m2, huge margin over next 355m away; footprint notch SE approximated, main block modelled.
Chosen GERS `38a9e6cb-d5e2-4035-8d0b-bf20a6966348` v4, score 36.2, dist 3.8 m,
area 812.5 m², Overture height None, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-95.15828090, 36.63741393), never the NRHP point
(-95.15806299499997, 36.63743383800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -20.7..15.7 m at -25°, v -12.4..14.0 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.

Heights eave 11.5 m / total 13.2 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 84002994 Craig County Courthouse
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3.5/3/3/4 = 3.50
Verdict: PASS
Largest discrepancy: four light Doric columns/central projection and red-brick vs light trim contrast do not read in render; facade is a flat window grid under parapet.
footprintProblem: none
Critique: Three-story rectangular massing, flat parapet/balustrade, regular bays and confident footprint (36.2, 3.8 m) fit; pilasters/columns coded but underscaled, attic/jail story not distinguished.
Regression/detail check: Bay rhythm regular; balustrade present, no spurious dormers/spire.
