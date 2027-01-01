---
nrhp_ref: '00000152'
name: Webster County Jails
state: georgia
county: webster
city: Preston
address: Unnamed city street at the jct. of Cass St. and Old Post Office Rd.
gers_id: 3cf94b8c-833f-4d9c-b530-3e8d5b05e001
overture_version: 4
status: finished
held_reason: null
lon: -84.53578405
lat: 32.0667221
eave_height_m: 3.2
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000152
sculpt: sculpt.py
anchor:
  lon: -84.53578405
  lat: 32.0667221
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b61d09ea4a2255c06633e25d89084040576023a4492255c0a2ef6e6589084040401e55a8492255c03c3833558b0840409edb3aee4a2255c0007ca64d8b084040b61d09ea4a2255c06633e25d89084040
  bbox:
  - -84.5358234
  - 32.0666921
  - -84.5357447
  - 32.0667521
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 7cfaefce-f3b8-4ee6-87e4-691d437e7d5b
  judge_agent: ce66972c-40a4-407c-b29d-eec628c88f29
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000152 — Webster County Jails

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Old Webster County Jail c.1856: one-story rectangular hand-hewn log building, weatherboard siding, raised-seam metal gable roof, single doors on north gable side and west lateral side (thick wood, iron bars), two barred window openings on lateral sides plus small barred window near west door, brick pier foundation, brick steps. Photo 1 viewed (old jail left, new jail right). c.1910 two-story brick New Jail is second contributing building, NOT modelled (matched footprint is Old Jail).

## Match decision

Chosen GERS `3cf94b8c-833f-4d9c-b530-3e8d5b05e001` v4, score 90.0, dist 0.0 m,
area 47.9 m², sources Microsoft ML Buildings. score90 point-in-footprint area47.9m2 (7.4x6.6m); second candidate 91m2 at 5.5m is New Jail, flagged not modelled; complex identity noted.
Anchor = footprint ring vertex-mean (-84.53578405, 32.06672210), never the NRHP point
(-84.53577111399994, 32.06669839800003). Identity confidence: high (score/name/point convergence).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -3.7..3.7 m, v -3.3..3.3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 3.2 m / total 5.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.42, 0.34, 0.26, 1], ROOF [0.55, 0.56, 0.57, 1],
ACCENT [0.18, 0.16, 0.14, 1], texture clapboard. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary
panorama search returned no panoramas near the ambiguous McRae/Bacon sites and
was not used elsewhere — NPS text/photos were the evidence (text-only where
Photos PDF is a not-digitized placeholder, noted above).

## Judge reviews

# Judge review — 00000152 Webster County Jails (Old Jail modelled)

Independent judge j-ga7 (separate from sculptor), local only. Evidence: nomination
Section 7 text + Photos PDF pages in cache-ga7 (photos 1-2 viewed (old jail left/foreground, new jail right); c.1910 New Jail is a second contributing building, not modelled); candidate.gltf rendered
with pipeline/render_gltf_png.py from both isometric sides (judge-render-00000152.png /
judge-render180-00000152.png in cache-ga7) and compared with the photo/text. Candidate
hash equals rounds/stage-3.gltf. Score order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Note: the PNG renderer ignores the wall baseColorTexture, so walls render tan;
materials are scored from the sculpt.py/README palette + texture type, not that tan.


Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: barred window/door detail and brick pier foundation are not legible (solid dark plinth instead of piers), and the New Jail half of the listing is absent
footprintProblem: none

Massing/roof: one-story rectangular log/weatherboard block with raised-seam metal gable roof matches Section 7 and photo 1 scale; roof pitch reads steep. Openings/bays: lateral windows and door/steps on both rendered sides approximate the documented two barred lateral windows plus small window and two single doors, but bars are not modelled. Features: brick steps and raised foundation present in simplified form; thick barred doors/triangular hinges absent. Materials/color: dark weatherboard + grey metal roof palette is convincing. Footprint fit: score 90 point-in-footprint, 47.9 m2 (7.4x6.6 m) matches the Old Jail; the 91 m2 neighbour is the New Jail, correctly not merged into this footprint.
Regression/detail check: stage-3 openings remain regular, no over-complication for a utilitarian building; silhouette — plain gable, no dormers/chimneys/signage documented or invented.
