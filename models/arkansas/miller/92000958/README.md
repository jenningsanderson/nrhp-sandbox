---
nrhp_ref: '92000958'
name: Averitt House
state: arkansas
county: miller
city: Mount Pleasant
address: US 71 W side, 6 mi. S of Texarkana
gers_id: be73c9bd-ee30-4ef3-9375-6b514086bb3b
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.96442106
lat: 33.34716274
eave_height_m: 3.3
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000958
sculpt: sculpt.py
anchor:
  lon: -93.96442106
  lat: 33.34716274
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000084ee377fb87d57c08b5f67f970ac404089d98129b97d57c09c2045f872ac404023394f2bbb7d57c04fd1ec1571ac4040ad50a4fbb97d57c0ec17ec866dac404036f22f38b97d57c0aa3ccb3d6eac4040247035fcb87d57c0aa5670896dac404013398e69b77d57c04a1aed026fac40406018552bb87d57c031b8414871ac404084ee377fb87d57c08b5f67f970ac4040
  bbox:
  - -93.9645489
  - 33.3470925
  - -93.9643196
  - 33.3472586
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 1.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000958 — Averitt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

c1933 single-story Rustic round-log house, irregular L plan of two intersecting gable sections, shed-roof NE front porch on four rough log posts, central entry flanked by 6/6 windows, fieldstone chimney at gable intersection, stone foundation, asphalt shingles, saddle-notched logs. Section 7 read; photo viewed. Log garage/storage outbuildings not in footprint, not modelled.

## Match decision

Chosen GERS `be73c9bd-ee30-4ef3-9375-6b514086bb3b` v5, score 32.2, dist 7.8 m,
area 220.4 m², sources Esri Community Maps.
score 32.2 dist 7.8m area 220.4m2 nearest, next candidate 290m away (isolated rural) - assumptive <=25m, identity_held.
Anchor = footprint ring vertex-mean (-93.96442106, 33.34716274), never the NRHP point
(-93.96437571599995, 33.34731465100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×15.3 m extents on footprint axes
   (u at -60°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.3 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 92000958 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/1/3 = 2.00
Verdict: HELD
Largest discrepancy: round-log walls render smooth tan and intersecting gables are oversized/steep for a single-story log house; floating windows at left
footprintProblem: none

Identity: identity_held assumptive nearest dist 7.8m, isolated rural (next 290m).
Critique: L-plan, porch posts and stone chimney attempted, but saddle-notched logs, fieldstone and 6/6 entry rhythm not legible.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
