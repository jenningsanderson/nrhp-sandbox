---
nrhp_ref: '96000174'
name: Johnson, J. A., Blacksmith Shop
state: minnesota
county: wilkin
city: Rothsay
address: Jct. of Main Ave. W. and 2nd St. W.
gers_id: 2e8fd9fc-29d3-4634-bfd8-227518141fe6
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest 28.3 score 11.7m'
lon: -96.28311555
lat: 46.47518455
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000174
sculpt: sculpt.py
anchor:
  lon: -96.28311555
  lat: 46.47518455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007427d87f1d1258c08dd88239d53c47402be56b851f1258c0400d2950d53c474025f785a11f1258c0f5f75278d03c47406e39f29b1d1258c042c3ac61d03c47407427d87f1d1258c08dd88239d53c4740
  bbox:
  - -96.2831806
  - 46.4751093
  - -96.2830505
  - 46.4752598
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest 28.3 score 11.7m'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000174 — Johnson, J. A., Blacksmith Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Johnson Blacksmith Shop built 1903 (listed dates 1912/1915 in form), 1.5-story gable-roofed woodframe false-front, 24x60ft, concrete foundation, wood-shingle roof, asbestos-shingle siding c.1940 over clapboard, central + large double forge chimneys, 6x10ft shed addition east, south facade 10x8ft three-door entrance + 5x8ft rear doors, 15 boarded 4/4 windows, painted sign under bracketed cornice (photo confirms false front, sign band, boarded windows, side shed).

## Match decision

Chosen GERS `2e8fd9fc-29d3-4634-bfd8-227518141fe6` v1, score 28.3, dist 11.7 m,
area 156.0 m², sources OpenStreetMap, evidence ['dist 11.7m'].
Nearest GERS 2e8fd9fc score28.3 dist11.7m area156m2 bbox10.0x16.6 vs documented 7.3x18.3m (134m2); assumptive <=25m with Main Ave frontage, margin 11.2 over 104m2 neighbour. Identity held.
Anchor = footprint ring vertex-mean (-96.28311555, 46.47518455), never the NRHP point [-96.28318910899998, 46.47500695900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.3×18.3 m block on footprint axes (u at 180°, front at +v, centre offset 0.0,0.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.62, 0.58, 0.5, 1], ROOF [0.32, 0.3, 0.3, 1],
texture shingle. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — wilkin 96000174 Johnson, J. A., Blacksmith Shop

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + NPS photo in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 4/3/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity is assumptive nearest (score 28.3, 11.7 m) and footprint bbox 10.0x16.6 m / 156 m2 does not match documented 7.3x18.3 m / 134 m2 modelled
footprintProblem: unsure-match

Critique: False front with bracketed cornice and blank painted-sign band, 1.5-story gable roof, large front doors, two upper front windows, side boarded-window rhythm, east shed and two forge chimneys match text/photo. Boarded 4/4 window treatment and sign lettering are not modelled. Regression/detail: openings regular, chimneys present, sign band correctly blank rather than invented lettering.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
