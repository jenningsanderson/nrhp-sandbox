---
nrhp_ref: 71000859
name: Pine Valley Chapel and Tithing Office
state: utah
county: washington
city: Pine Valley
address: Main and Grass Valley Sts.
gers_id: 64fea7bc-23e9-4b32-86a6-93e69ba2665c
overture_version: 2
status: finished
identity_held: false
lon: -113.51461483333333
lat: 37.39187915
eave_height_m: 7.6
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000859
anchor:
  lon: -113.51461483333333
  lat: 37.39187915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007a14538eee605cc037f5262b2bb24240564f41d9ef605cc08a07ef062cb24240c016050bf1605cc0518b1c7d27b242403836960bf0605cc0e05fa9d326b2424038222933ef605cc0e1a7604326b2424003fbf900ee605cc01a2433cd2ab242407a14538eee605cc037f5262b2bb24240
  bbox:
  - -113.5147121
  - 37.3917927
  - -113.5145266
  - 37.3919686
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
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

# 71000859 — Pine Valley Chapel and Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1868 ship-built wood-frame chapel 32'3 x 52'4 ft excl. steps, two stories + gabled attic prayer room + basement, New England form; photo p.1 viewed looking northeast: white clapboard, steep gable, small belfry/cupola at front gable, exterior double stair with landings to upper front door, two levels of tall side windows. Small 16x27 ft red-brick tithing office east of chapel is a separate building not in this footprint; flagged, chapel modelled.

## Match decision

NRHP point ~290 m NW of chapel; candidates there rejected. Reassigned to named 'Pine Valley Chapel' footprint 64fea7bc (179 m2 trace incl. steps) from same Overture release; documented 9.8x16.0 m chapel modelled within trace.
Anchor = footprint ring vertex-mean (-113.51461483333333, 37.39187915), never the NRHP point
[-113.51635573399994, 37.394139761000076]. Footprint 179.1 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name Pine Valley Chapel. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 13.6 m. Eave 7.6/ridge 11.4, belfry top 13.6 m from photo vs 16.0 m length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4.5/4/4.5/4/4 = 4.20
Verdict: PASS
Largest discrepancy: Side elevation shows six tall bays where photo suggests five, and the separate red-brick tithing office is (correctly per README) not in this footprint; white clapboard, steep gable, front belfry and exterior double stair match well.
footprintProblem: none
Regression check: Two levels of tall windows in strict rhythm, open double stair with landings, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named Pine Valley Chapel footprint, 179 m2 incl. steps vs documented 9.8x16.0 m chapel; white wall (0.93,0.91,0.86) correct. All categories meet the bar.
