---
nrhp_ref: 08000725
name: Swift Building
state: arkansas
county: miller
city: Texarkana
address: 410 E. Broad St.
gers_id: 028abb63-a1ad-4b25-8656-6ec6f3eaf7e8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.03912595
lat: 33.42494457
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000725
sculpt: sculpt.py
anchor:
  lon: -94.03912595
  lat: 33.42494457
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005f1ca6c7808257c00b992b836ab6404056783cd2858257c0ea8c391966b640404cedfb26838257c05f0a0f9a5db64040250dc9247e8257c0455a74fc61b640406627cd307f8257c08b70935165b64040652195bd808257c0d99d49f663b64040b87b1409818257c0b5650ae764b64040e805e9737f8257c0a2f4e04966b640405f1ca6c7808257c00b992b836ab64040
  bbox:
  - -94.0394178
  - 33.4247315
  - -94.0389492
  - 33.4251255
publishable: false
footprint_problem: too-big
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

# 08000725 — Swift Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1920 two-story vernacular commercial Swift Meat Co building, dark brick, flat roof brick parapet cast-concrete capping stepped rises front, parapet brick panels, second-story band of 3/1 double-hung sets symmetric around center single, first center glass door+transom, window sets one side, recessed loading dock other side, blank SW side, rear dock+windows, two rear chimneys. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `028abb63-a1ad-4b25-8656-6ec6f3eaf7e8` v2, score 90.0, dist 0.0 m,
area 1005.8 m², sources OpenStreetMap, Microsoft ML Buildings, name None.
score 90.0 point-in-footprint area 1006m2 margin 65.6; 33.5x33.8m deep commercial block.
Anchor = footprint ring vertex-mean (-94.03912595, 33.42494457), never the NRHP point
(-94.03907485599996, 33.424927627000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.5×33.8 m block on footprint axes
   (u at -150°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 08000725 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 2/2/1/2/3 = 2.00
Verdict: HELD
Largest discrepancy: front second-story 3/1 window band, stepped parapet panels, entry and loading dock do not read at correct scale
footprintProblem: too-big

Identity: high point-in-footprint score 90, but footprint extent questionable.
Critique: Flat parapet block only; openings tiny/clustered on a huge blank 33.5x33.8m square, dark brick renders tan, rear chimneys/dock absent. Footprint likely includes more than the two-story building.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
