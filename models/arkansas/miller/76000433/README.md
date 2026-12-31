---
nrhp_ref: '76000433'
name: Dean House
state: arkansas
county: miller
city: Texarkana
address: 1520 Beech St.
gers_id: 9ec1c2ad-c5e7-4eb6-8bf3-744c2f943148
overture_version: 5
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -94.03857867
lat: 33.43874638
eave_height_m: 7.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000433.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000433.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000433
sculpt: sculpt.py
anchor:
  lon: -94.03857867
  lat: 33.43874638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000da3faabc788257c0496018552bb8404010e03ebc788257c0733bea9e2bb8404092e9d0e9798257c0317a6ea12bb84040b04797ed798257c08143030c26b84040b0c0fcba788257c0c3047f0926b84040e66091ba788257c0289cdd5a26b8404093686e2a778257c0695d595826b84040c908032a778257c05daf9fb426b840409ae326b4768257c0c8efc8b326b84040dba4a2b1768257c0fc0a88ff2ab84040a5a54d30778257c091ca5e002bb84040db45e22f778257c08b2194522bb84040da3faabc788257c0496018552bb84040
  bbox:
  - -94.0386919
  - 33.4386608
  - -94.0384945
  - 33.4388315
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

# 76000433 — Dean House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1911 two-story weatherboard Colonial Revival Dean-Daniel House, front west; massive two-story front portico full entablature triglyphs/mutules on large paired Tuscan columns, three bays, irregular roofline, massive central dormer Palladian window Gibbs surround, front door sidelights/transom Classical architrave, bracketed box cornices, porte-cochere south paired columns on piers, porches north+east, stepped two-tier walkway. Section 7 read.
Photos PDF returned a placeholder PNG for this tranche; photo sheets are
embedded in the Text PDF where digitized. Mapillary panoramas: none found
within 150 m for the ambiguous/recent refs checked (06001313, 08000726,
08000727, 08000728, 100009342, 100011830); not used.

## Match decision

Chosen GERS `9ec1c2ad-c5e7-4eb6-8bf3-744c2f943148` v5, score 24.1, dist 15.9 m,
area 314.3 m², sources Esri Community Maps, Microsoft ML Buildings, name None.
Rejected nearest 38m2 shed/garage (score38.4 dist1.6m, too small for two-story house); chosen 314m2 house dist15.9m score24.1, cardinal 18.9x18.3m. Assumptive, identity_held.
Anchor = footprint ring vertex-mean (-94.03857867, 33.43874638), never the NRHP point
(-94.03886283799994, 33.43871083100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×18.3 m block on footprint axes
   (u at 90°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as
   documented; lettering not modelled.

Heights eave 7.2 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge — 76000433 (Miller County, Arkansas)

Independent judge (not sculptor). Evidence: nomination Section 7 in cache-miller-a/b (Photos PDF is placeholder PNG; photo sheets in Text PDF where digitized; 100009342/100011830 nomination not digitized), README match/evidence, render of candidate.gltf via pipeline/render_gltf_png.py. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: massive two-story paired-Tuscan portico and central Palladian dormer do not read
footprintProblem: none

Identity: identity_held assumptive: 314m2 house dist 15.9m after rejecting 38m2 shed nearest.
Critique: Hip roof and porte-cochere present; three-bay front, triglyph entablature, bracketed cornices and north/east porches absent/sparse. Weatherboard color plausible.
Regression/detail check: window regularity and silhouette checked against Section 7 (dormers, chimneys, turret/spire vs finial, signage/inscription, porch columns); defects above are placement/legibility, not added complexity. No sculpt.py edited.
