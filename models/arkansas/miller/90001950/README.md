---
nrhp_ref: '90001950'
name: Wynn--Price House
state: arkansas
county: miller
city: Garland
address: Price St.
gers_id: 22fe028a-e259-4af0-8ca8-02bfde14cabb
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.72262579
lat: 33.36310319
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001950
sculpt: sculpt.py
anchor:
  lon: -93.72262579
  lat: 33.36310319
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001000000058eab4c93c6e57c0ecc4403278ae4040ab75e2723c6e57c002b3e7d77bae4040e0b07e7d3e6e57c09d2ff65e7cae40405d4590943e6e57c044ea2c697bae4040a4a99ecc3f6e57c0a9818bba7bae4040d9603cde3f6e57c04460f6fc7aae40409db81caf406e57c00e057d337bae4040afdef2a2406e57c02c0483b57bae4040678819d0416e57c03e9d86037cae40400ecaea0c426e57c0ec62e47679ae40407a861513406e57c039a407f478ae4040a41ccc26406e57c04bcd792178ae40401baf8a813f6e57c0a5a2b1f677ae404069c29bda3e6e57c069b812cb77ae40404b4dccc43e6e57c03343f4b578ae404058eab4c93c6e57c0ecc4403278ae4040
  bbox:
  - -93.7227814
  - 33.3630308
  - -93.7224395
  - 33.3631705
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001950 — Wynn--Price House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

Greek Revival plantation house: central two-story gable section with full-front two-story columned pedimented portico + balustraded balcony, flanked by single-story hyphens and single-story end-gable temples with columned porticos, moved-in rear section on east hyphen (modified E plan), weatherboard, asphalt shingle gables, three red brick chimneys, double-leaf entry with entablature, 6/6 and 9/6 sash. Section 7 read; photo viewed (tree-obscured).

## Match decision

Chosen GERS `22fe028a-e259-4af0-8ca8-02bfde14cabb` v5, score 40.0, dist 82.2 m,
area 324.8 m², sources OpenStreetMap, Microsoft ML Buildings.
score 40.0 name-sim 1.00 'Wynn-Price House' dist 82.2m area 324.8m2 - exact-name match, NRHP point offset; rejected nearer unnamed 168m2. Identity high by name, distance flagged.
Anchor = footprint ring vertex-mean (-93.72262579, 33.36310319), never the NRHP point
(-93.72356989399998, 33.36347124200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.0×15.6 m extents on footprint axes
   (u at 175°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.4 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 90001950 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: detached floating window at right and end-temple porticos/balustraded balcony only partly read
footprintProblem: none

Identity: high by exact name Wynn-Price House despite point offset 82.2m.
Critique: Central two-story portico, hyphens and end temples give correct Greek Revival E-plan massing; weatherboard/gable/chimneys present. Fix floating opening and column/balcony detail.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
