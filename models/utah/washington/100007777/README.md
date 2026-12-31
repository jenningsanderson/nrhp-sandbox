---
nrhp_ref: 100007777
name: La Verkin Hydroelectric Power Plant
state: utah
county: washington
city: La Verkin
address: Off South State St.
gers_id: e68b3618-85bf-4aa9-b124-002772620c14
overture_version: 2
status: finished
identity_held: false
lon: -113.279516925
lat: 37.19589605
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://history.utah.gov/wp-content/uploads/2022/03/PRES-UT_Washington-County_LaVerkin-Power-Plant_form.pdf
  nomination_photos: https://history.utah.gov/wp-content/uploads/2022/03/PRES-UT_Washington-County_LaVerkin-Power-Plant_form.pdf
    (photos in same form; NPS pdfhost not digitized)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007777
anchor:
  lon: -113.279516925
  lat: 37.19589605
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000015014eefe2515cc0a4ed4e2d11994240e0a8705fe2515cc01f31d52714994240a975d146e4515cc0c03c091115994240146e43d6e4515cc044f982161299424015014eefe2515cc0a4ed4e2d11994240
  bbox:
  - -113.2795921
  - 37.1958367
  - -113.2794417
  - 37.1959554
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 100007777 — La Verkin Hydroelectric Power Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1929 two-story square brick power plant facing west, concrete foundation, medium gable roof ridge E-W with terra-cotta tiles and exposed rafters, soldier-bond brick bands at lintel levels; west elevation symmetrical 3 bays, central entrance, large multi-pane steel windows flanking below, three steel casements above, gable-apex window; half-story north entrance into hillside. Nomination photos viewed.

## Match decision

Candidate e68b3618 point-in-footprint, score 90.0, 113 m2; accepted.
Anchor = footprint ring vertex-mean (-113.279516925, 37.19589605), never the NRHP point
[-113.27948799999996, 37.19589300000007]. Footprint 112.8 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 9.4 m. Eave 7.0/ridge 9.4 m: two industrial stories vs ~10.5 m square plan.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90/180/270 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/4/3.5/3.5/4.5 = 3.90
Verdict: PASS
Largest discrepancy: Roof terra-cotta (0.55,0.32,0.22) is too close in hue to brick wall (0.62,0.36,0.26), flattening the elevation; soldier bands, exposed rafters, symmetrical 3-bay west front with central entrance and gable-apex window are present (az180).
footprintProblem: none
Regression check: Large multi-pane windows regular on both levels/elevations, gable roof correct, no floating features; bowtie window marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Point-in-footprint 113 m2 square plan fits documented plant. All categories meet the bar.
