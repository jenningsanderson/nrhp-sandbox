---
nrhp_ref: '89002118'
name: US Post Office--Kellogg Main
state: idaho
county: shoshone
city: Kellogg
address: 302 S. Division
gers_id: ce5049bf-b7e8-43fa-b9a9-4b3a76fa0caf
overture_version: 2
status: finished
held_reason: null
lon: -116.12171004999999
lat: 47.534520900000004
eave_height_m: 5.0
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002118
sculpt: sculpt.py
anchor:
  lon: -116.12171004999999
  lat: 47.534520900000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ab64b61ac8075dc098a3c7ef6dc447406ec72f17cc075dc098a3c7ef6dc447406ec72f17cc075dc0b3e3d06c68c44740ab64b61ac8075dc0b3e3d06c68c44740ab64b61ac8075dc098a3c7ef6dc44740
  bbox:
  - -116.1218317
  - 47.5344368
  - -116.1215884
  - 47.534605
publishable: true
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002118 — US Post Office--Kellogg Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (point at footprint, score 40).

## Evidence (Section 7 read; Photos PDF viewed)

Classical Revival one-story red brick post office on concrete basement platform, flat tar roof, terra cotta sills/lintels/coping. East front symmetrical: centered entry, two window bays each side, fixed 20-light windows (orig 8/12 sash), fluted pilasters/entablature, 5 concrete steps granite landing, lanterns. North facade four bays; square brick chimney rear; loading platform south rear lower. Photos from NE/east/SE.

## Match decision

Chosen ce5049bf v2 (score 40.0, dist 0.0 m, 18.3x18.6 m) top with margin; rejected 7024ed47 oversize block west and small south blocks.
Anchor = footprint ring vertex-mean (-116.12171004999999, 47.534520900000004), never the NRHP point
(-116.12178313399994, 47.534605396000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3x18.6 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.0 m / total 5.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.35, 0.33, 0.3, 1], accent [0.92, 0.9, 0.85, 1], texture brick.
Gaps: Rear/south openings not documented in detail; kept sparse. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 89002118

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Fluted pilasters/entablature and lanterns are missing and the south loading platform is a plain strip; chimney reaches 7.6m vs 5.6m total.
footprintProblem: none

Square flat-roofed red-brick block on the point-in footprint, symmetrical east front (entry plus two bays each side), four-bay north side, steps and terra-cotta-light trim match photos/text.
