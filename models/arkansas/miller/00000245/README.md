---
nrhp_ref: '00000245'
name: Texarkana US Post Office and Courthouse
state: arkansas
county: miller
city: Texarkana
address: Fifth St. and State Line Ave.
gers_id: e1ecfe0e-13c2-4a74-b786-5cee76d21a7d
overture_version: 6
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.04308511
lat: 33.42559009
eave_height_m: 13.5
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000245
sculpt: sculpt.py
anchor:
  lon: -94.04308511
  lat: 33.42559009
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000027000000f53691f4c48257c00f1ce1fe6db64040f53691f4c48257c0c89d2d7b6db6404019cbf44bc48257c09e1e80796db640401f49490fc38257c0dada0c816db640404fb9782ec28257c0ec17ec866db6404008dfa062c18257c0d4d51d8b6db6404015d51176c08257c07bd2d3916db64040278b5649bf8257c08c0fb3976db640402d90453fbf8257c0a85e6d7b71b64040570ff340bf8257c03507ad2c76b64040ecb7c02fbf8257c0c9c6832d76b64040b600231ebf8257c0c9c6832d76b64040275d4425bf8257c04bf553d279b640401b3c5d27bf8257c015f6fe507ab64040c24f1c40bf8257c015f6fe507ab640404bee0b43bf8257c0c666ecf07cb64040092d9045bf8257c001c11c3d7eb640409eec6646bf8257c0a74709b07eb640409eec6646bf8257c05f7b664980b6404068bfffa0bf8257c0cabb8f4880b640409283c8d8bf8257c0cabb8f4880b64040f188658ec08257c035fcb84780b64040e492f47ac18257c00c7d0b4680b64040d8405f1fc28257c077bd344580b64040eac2595bc28257c077bd344580b6404073bd6da6c28257c0e2fd5d4480b64040907758f2c28257c0e2fd5d4480b640404ffbf72ac38257c0e2fd5d4480b64040431f2c63c38257c04d3e874380b640409cdabeecc38257c0b87eb04280b64040d74e9484c48257c04d3e874380b640400def2884c48257c03d0d18247db64040cb44b698c48257c03d0d18247db640400c795ff0c48257c03d0d18247db6404036f80cf2c48257c04f1ce5057db64040005878f2c48257c0afe29ef87bb64040005878f2c48257c073f8ffcc7bb64040cbb7e3f2c48257c015866d3079b64040f53691f4c48257c00f1ce1fe6db64040
  bbox:
  - -94.0432712
  - 33.4252159
  - -94.0429149
  - 33.42579
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 1.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000245 — Texarkana US Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1933 five-story Beaux-Arts post office/courthouse on State Line Ave; rusticated Texas pink granite plinth (basement+1st), gray Arkansas limestone walls, south primary facade with four colossal two-story Ionic columns bracketed by Tuscan pilasters, three arched entries, dentiled entablature at fifth floor, setback penthouse with inscription, east/west three-bay projected end blocks + seven-bay midsection, tall two-story courtroom windows at north ends, north loading platform canopy. Section 7 read; Photos PDF placeholder, photo sheets in Text PDF.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `e1ecfe0e-13c2-4a74-b786-5cee76d21a7d` v6, score 37.4, dist 2.6 m,
area 2024.3 m², sources OpenStreetMap, Microsoft ML Buildings, name United States Post Office.
score 37.4 dist 2.6m area 2024m2 name 'United States Post Office', margin large over 65m2 neighbour; 33x63m cardinal rectangle fits long E/W elevations.
Anchor = footprint ring vertex-mean (-94.04308511, 33.42559009), never the NRHP point
(-94.04289699299994, 33.42523825300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.6×63.5 m block on footprint axes
   (u at 180°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 13.5 m / total 16.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 00000245 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/1/3/4 = 2.40
Verdict: HELD
Largest discrepancy: five-story Beaux-Arts height and colossal Ionic south portico do not read; render is a low slab with sparse openings
footprintProblem: none

Identity: high: named United States Post Office, score 37.4, dist 2.6m.
Critique: Section 7: 5-story, pink-granite plinth, limestone, 4 colossal 2-story Ionic columns, 3 arched entries, dentiled entablature, setback penthouse. Render shows plinth band and setback roof only; bay rhythm (7-bay midsection, 3-bay ends) and courtroom windows largely absent.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
