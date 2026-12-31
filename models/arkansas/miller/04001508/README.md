---
nrhp_ref: 04001508
name: Ahern, Patrick J., House
state: arkansas
county: miller
city: Texarkana
address: 403 Laurel st.
gers_id: 89ca7f2b-63b9-47bf-95d4-d478142a9ed4
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03922325
lat: 33.42582509
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001508
sculpt: sculpt.py
anchor:
  lon: -94.03922325
  lat: 33.42582509
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a0f42ad7808257c0b7fc76c883b64040641ef983818257c0443b5dcc85b640405ddceb49858257c005fc1a4982b640407b264575848257c0bff968cc7fb6404034075273838257c0060253bc80b64040e139a5cd828257c06cb98ecc7eb64040ff6959ad828257c05aaac1ea7eb64040653b3a09808257c065f0e65f81b64040a0f42ad7808257c0b7fc76c883b64040
  bbox:
  - -94.0393853
  - 33.4257446
  - -94.0390647
  - 33.4259582
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001508 — Ahern, Patrick J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1906 Classical Revival concrete-block house, front NE Laurel St; hipped slate roof boxed dentil eave, two-story Ionic columns + concrete balustrade wraparound porch front+SE, five columns front, dormers front/SE/NW (2 windows) + SW (1), upper balcony front, enclosed sleeping porch SE with ribbon 4/4 windows over two concrete bays, five concrete chimneys, retaining wall/steps. Section 7 read. Garage (contributing, c1925) not in chosen footprint, not modelled.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `89ca7f2b-63b9-47bf-95d4-d478142a9ed4` v3, score 12.9, dist 81.6 m,
area 369.9 m², sources OpenStreetMap, Microsoft ML Buildings, name P. J. Ahern Home.
Rejected nearest UAMS Southwest 1629m2 (score27.3, wrong institution); chosen named 'P. J. Ahern Home' 370m2 dist 81.6m name-sim 0.51 - name/address convergence, NRHP point offset. Identity confidence high by name, distance flagged.
Anchor = footprint ring vertex-mean (-94.03922325, 33.42582509), never the NRHP point
(-94.03992108499995, 33.426435765000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.5×24.5 m block on footprint axes
   (u at -60°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 7.6 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 04001508 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: two-story Ionic wraparound porch with balustrade (five front columns) is not legible; elevations mostly blank
footprintProblem: none

Identity: high by name P. J. Ahern Home despite NRHP point offset 81.6m; nearest institution correctly rejected.
Critique: Hipped slate roof, dormers and chimneys present. Sleeping-porch ribbon, upper balcony, dentil eave and concrete-block material not readable.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
