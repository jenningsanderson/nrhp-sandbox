---
nrhp_ref: '78000611'
name: Texarkana Union Station
state: arkansas
county: miller
city: Texarkana
address: State Line and Front St.
gers_id: a8e3f48f-86e4-48e6-858a-3e8c0ef09139
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.04292155
lat: 33.41999325
eave_height_m: 13.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000611.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000611.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000611
sculpt: sculpt.py
anchor:
  lon: -94.04292155
  lat: 33.41999325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e0f599b3be8257c07ef2c17cc3b5404086aa984abf8257c095b88e71c5b5404031105f81c38257c0af7c96e7c1b54040c617edf1c28257c0746a1d0bc0b540405364085bc78257c0e7035d56bcb54040dc4d4b07c68257c08436efeeb7b54040c8201c58b38257c0c9213da0c7b54040037b4ca4b48257c0503b57efcbb54040e0f599b3be8257c07ef2c17cc3b54040
  bbox:
  - -94.0434177
  - 33.4196757
  - -94.0421963
  - 33.4202861
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.0
  - 2.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000611 — Texarkana Union Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1928-30 Renaissance Revival three-story brick/terra-cotta union station, symmetrical five-bay plan, central bay projecting with three tall Roman arches between coupled pilasters, stone frieze inscribed Union Station, dentil cornice, clock centered in parapet, side wings stepping down/back, 1/1 windows with transoms, stone story line at first level, entrance canopy. Section 7 read; photo sheet in Text PDF viewed (Photos PDF placeholder).

## Match decision

Chosen GERS `a8e3f48f-86e4-48e6-858a-3e8c0ef09139` v3, score 115.0, dist 0.0 m,
area 2137.9 m², sources OpenStreetMap, Microsoft ML Buildings.
score 115.0 point-in-footprint dist 0.0m area 2137.9m2 name-sim 1.00 'Texarkana Union Station', margin 100 over Bi-State Justice Center; identity high. Wedge/long footprint modelled as stepped central block + wings within outline extents.
Anchor = footprint ring vertex-mean (-94.04292155, 33.41999325), never the NRHP point
(-94.04262035499994, 33.420099598000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 119.1×25.3 m extents on footprint axes
   (u at 25°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 13.0 m / total 14.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 78000611 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/1/2/3 = 2.00
Verdict: HELD
Largest discrepancy: three-story central bay with three Roman arches, clock parapet, frieze and canopy absent; model reads as low stepped sheds
footprintProblem: complex

Identity: high: exact name, score 115, point-in; wedge/complex footprint.
Critique: Long stepped wings follow wedge extents but height/symmetry and Renaissance Revival brick/terra-cotta detail lost; windows are tiny ticks, floating elements at end.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
