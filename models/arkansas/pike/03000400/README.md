---
nrhp_ref: '03000400'
name: Murfreesboro Cities Service Station
state: arkansas
county: pike
city: Murfreesboro
address: NE side of the Town Square
gers_id: 5cee674a-aa74-4a72-a915-a2af683eff1e
overture_version: 1
status: held
held_reason: 'identity held: see README match decision'
lon: -93.68942385
lat: 34.06255575
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000400
sculpt: sculpt.py
anchor:
  lon: -93.68942385
  lat: 34.06255575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007acd06f41d6c57c04059e7ce02084140a240440f216c57c0998a43ec02084140139d6516216c57c000146dd800084140eb2928fb1d6c57c0a6e210bb000841407acd06f41d6c57c04059e7ce02084140
  bbox:
  - -93.6895195
  - 34.0625223
  - -93.6893282
  - 34.0625892
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000400 — Murfreesboro Cities Service Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

English Revival Cities Service Station, brick (white-painted in photos) continuous brick foundation, steep intersecting gable roof diamond asphalt shingles, oculus in each of three gables (Cities Service logo), west front two large picture windows flanking door, green fabric awnings, south/north one large window + panelled door + awnings + oculus, east rear four small high windows two vertical muntins. Section 7 read, photos viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `5cee674a-aa74-4a72-a915-a2af683eff1e` v1, score 30.2, dist 9.8 m,
area 122.6 m², sources OpenStreetMap.
Chosen 3rd candidate score 30.2, dist 9.8m, area 122.6m2 (17.6x7.4m E-W): explicit rejection of nearer 390m2 N-S and 567m2 blocks as far too large/wrong orientation for small station; size/orientation/NE-square position converge. identity_held assumptive (score<34, dist<=25m).
Anchor = footprint ring vertex-mean (-93.68942385, 34.06255575), never the NRHP point
(-93.68962597199999, 34.06252158500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0°, v=u+90°), roof/tower massing per nomination (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/awnings/porch/chimneys/dormers/signage discs as documented; lettering not modelled (Stage 3).

Heights eave 3.4 m / total 7.6 m from nomination form and photo proportion.
Palette wall [0.9, 0.88, 0.84, 1], roof [0.22, 0.22, 0.24, 1], accent [0.16, 0.35, 0.24, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos in Text PDF were sufficient (Photos PDF is a placeholder image, not digitized photos).

## Judge reviews

# Judge — 03000400 Murfreesboro Cities Service Station (arkansas/pike)

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 text and photos from sculptor cache (cache-calhoun-pike / cache-grant; Photos PDF placeholder where noted in README), candidate.gltf rendered both isometric directions with pipeline/render_gltf_png.py (wall texture not rendered — materials judged from palette/texture spec in sculpt.py/README). Pass bar: mean>=3.5, none<3, footprint>=3. Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: assumptive identity (score 30.2, nearer larger blocks rejected) and sparse side/rear small-window rhythm
footprintProblem: none

Steep intersecting gables, white-painted brick, dark diamond-shingle roof, front picture windows flanking door, green awnings and gable oculus match photos/Section 7 well. South/north large window+door and east four small high windows are only partly legible. Footprint size/orientation (17.6x7.4 m) converges with the small station, hence fit 3 despite identity_held.

Regression/detail: front openings regular/symmetric; oculus present in gable (logo lettering absent, acceptable); no invented chimney/dormer; awnings correct green accent.
