---
nrhp_ref: '82002124'
name: Bottoms House
state: arkansas
county: miller
city: Texarkana
address: 500 Hickory
gers_id: 463c0739-c0e8-4b56-9b38-68914a54679c
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.03487773
lat: 33.42905958
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002124
sculpt: sculpt.py
anchor:
  lon: -94.03487773
  lat: 33.42905958
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000003ba92f4b3b8257c0292b3c1ee9b6404011b754ef3a8257c0b9759208e8b64040a177746d398257c08fc29a6fe9b6404095c9bac9398257c0e7357689eab640400d175eee388257c08813984eebb6404041b1ba7a3a8257c0628731e9efb64040ffd2fdf73b8257c0393cce7eeeb640405849754b3c8257c0fdc1c073efb64040b14687d13d8257c02d7aa702eeb64040b73709ef3c8257c040a951a3ebb640400b7e1b623c8257c01730dc14eab64040ff733d763c8257c0233aba00eab64040d55350f63b8257c0b3fad97ee8b640403ba92f4b3b8257c0292b3c1ee9b64040
  bbox:
  - -94.0350231
  - 33.4289561
  - -94.0347248
  - 33.4291965
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002124 — Bottoms House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photo sheets in Text PDF viewed; Photos PDF placeholder)

1910 two-and-half-story buff-brick Prairie/Craftsman house, broad tile clipped-gable (gambrel-profile) roof, prominent central gable dormer with half-timbering + four diamond windows, one-story hip-roofed front porch on huge brick piers with cast-stone capitals/urns flanking central entrance + second-floor balcony, porte-cochere at west corner, 12/1 upper windows, cast-stone banding, exposed rafters, two brick chimneys, Tudor-arched entry with beveled-glass sidelights. Section 7 read; photo viewed.

## Match decision

Chosen GERS `463c0739-c0e8-4b56-9b38-68914a54679c` v5, score 90.0, dist 0.0 m,
area 420.7 m², sources Esri Community Maps, Microsoft ML Buildings.
score 90.0 point-in-footprint dist 0.0m area 420.7m2, margin 71.9; identity high.
Anchor = footprint ring vertex-mean (-94.03487773, 33.42905958), never the NRHP point
(-94.03487462799995, 33.42900340500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.8×19.8 m extents on footprint axes
   (u at 120°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary checked where identity was ambiguous (no panoramas within
150 m) or not needed where NPS text/photos were sufficient.

## Judge reviews

# Judge — 82002124 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: central half-timbered gable dormer with four diamond windows and front porch/balcony do not read from render
footprintProblem: none

Identity: high: point-in score 90 margin 71.9.
Critique: Clipped-gable tile roof, buff walls, chimneys and regular 12/1-type openings present; huge brick porch piers/urns, porte-cochere and cast-stone banding weak. Closest to bar but mean below 3.5.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
