---
nrhp_ref: '03001456'
name: Texarkana, Arkansas, Municipal Building
state: arkansas
county: miller
city: Texarkana
address: Walnut and third Sts.
gers_id: 4039d017-dd73-4adc-870f-6f176e1feca0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.03987387
lat: 33.42370959
eave_height_m: 9.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001456
sculpt: sculpt.py
anchor:
  lon: -94.03987387
  lat: 33.42370959
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000006968a8f68e8257c0e07fd01f3fb64040d4d0aba6908257c0224784903db64040640a31f28d8257c00e99976835b64040b2adb02a8c8257c0ea46b30d37b640401e7baccf8b8257c0cd8f64fb35b64040661cd94b898257c00127254e38b64040d03989528c8257c0c118366f41b640401deb3df08c8257c0d2ab014a43b640401c3e8e8b8f8257c0809f71e140b640406968a8f68e8257c0e07fd01f3fb64040
  bbox:
  - -94.0400788
  - 33.4235049
  - -94.0396299
  - 33.4239285
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001456 — Texarkana, Arkansas, Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1927-30 Collegiate Gothic/Art Deco municipal building, gray stone, metal mansard roof (replacing tile), three parts: fire station wing (3 roll-up bays, medallions), central auditorium (fanlight entries, French doors with iron balconies A.M.A., casements, CIVIC DUTY/JUSTICE/PROSPERITY panels, stained glass top floor), city hall wing; SW city-hall facade seven bays central entrance; NE fire side eight bays. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `4039d017-dd73-4adc-870f-6f176e1feca0` v3, score 54.3, dist 4.2 m,
area 1057.3 m², sources OpenStreetMap, Microsoft ML Buildings, name Texarkana Arkansas City Hall.
Chosen candidate 1 'Texarkana Arkansas City Hall' score 54.3 dist 4.2m area 1057m2; rejected top candidate fire-station-only 384m2 rectangle as partial wing of same complex (overlaps chosen footprint). Identity confidence high for complex, footprint merged/complex flagged.
Anchor = footprint ring vertex-mean (-94.03987387, 33.42370959), never the NRHP point
(-94.03964087899999, 33.42368724000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.3×42.8 m block on footprint axes
   (u at 30°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 9.0 m / total 14.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 03001456 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: three-part fire-station/auditorium/city-hall program, roll-up bays and fanlight/French-door bays do not read
footprintProblem: merged

Identity: high for complex: named City Hall score 54.3 dist 4.2m; footprint merged/complex.
Critique: Steep metal mansard masses and gray stone present, but openings are sparse slots; medallions, inscription panels, balconies and 7/8-bay fronts absent. Chosen footprint overlaps rejected fire-wing footprint.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
