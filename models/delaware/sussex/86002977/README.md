---
nrhp_ref: '86002977'
name: Sussex National Bank of Seaford
state: delaware
county: sussex
city: Seaford
address: 130 High St.
gers_id: 26ca687d-2713-4ad9-8345-f75ac31d538b
overture_version: 1
status: finished
lon: -75.61364221666666
lat: 38.6405217
eave_height_m: 4.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002977
anchor:
  lon: -75.61364221666666
  lat: 38.6405217
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c4398f2f46e752c054461273ff514340bebb3a6c47e752c0cb7cac85fe51434071523d3e46e752c03ee8d9acfa514340d74bf84a45e752c0684de262fb514340adb5413745e752c0d3e92faafb51434066c1c41f45e752c0f6bf12fefb514340c4398f2f46e752c054461273ff514340
  bbox:
  - -75.6137343
  - 38.6404625
  - -75.613594
  - 38.6406082
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: c8933a37-5816-42f2-8fb5-244dc90ef888
  judge_agent: a8b2750a-467a-411f-8e49-3453b373564c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002977 — Sussex National Bank of Seaford

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text description + Photos 1,3 viewed (front/east side). 1887 two-bay one-story rectangular brick commercial building, low hipped roof, elaborate brick cornice, heavy corner brackets, rosettes on entablature, two spires and a gable at the clipped entrance corner with wooden door/large glass pane/arched brick surround, two chimneys on west side of roof, large showcase window on facade, three three-quarter segmental-arch windows on east side. Painted brick in photos.

## Match decision

REASSIGNED to candidate 26ca687d (exact Overture name 'Sussex National Bank of Seaford', score 28.8, dist 36.2 m, 103.2 m2): 7.1x14.4 m rectangle with clipped SE corner matches two-bay one-story form + clipped entrance exactly, and its centroid matches published coordinates 38.64056,-75.61361. Top candidates 60bc09c3/89c5e65f (218/205 m2, point-in/near) rejected as larger neighbouring buildings; NRHP point is offset NE. Identity confident.
Chosen GERS 26ca687d-2713-4ad9-8345-f75ac31d538b v1, score 28.8, dist 36.2 m, area 103.2 m2,
Overture height None, sources ['OpenStreetMap'], name 'Sussex National Bank of Seaford',
evidence ["name-sim 1.00 'Sussex National Bank of Seaford'"]. NRHP point [-75.61322555499999, 38.64065871500003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61364221666666, 38.6405217), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Clipped-corner prism u-4.3..2.9 v-5.2..9.2, elaborate cornice band + brackets, low hip roof behind, showcase front, arched clipped-corner door with gable + two spires, three east segmental windows, west chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/brackets/chimneys/dormers as documented; lettering not modelled.

Heights: eave 4.6 m, total 6.9 m. Eave/cornice 4.6 m, low hip top 6.0 m, corner spires 6.9 m from Photos 1,3 proportions (one tall story); Overture height null.
Uncertainties: Hip roof over clipped corner approximated under cornice; rosettes not modelled. Anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 86002977

Final scores: 3.0/4.0/3.5/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: Low hipped roof rises too prominently above the cornice; in photos it is barely visible behind the parapet/cornice.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Independent judge (did not sculpt); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-S2*.

Massing/roof: one-story two-bay clipped-corner block correct, roof form right but too tall/visible. Openings: three-pane showcase front, arched clipped-corner door, three segmental-arch east windows match text/photos. Features: elaborate cornice band, brackets, corner gable and two spires present, though spires/gable small and rosettes omitted. Materials: painted pale brick with trim correct. Footprint: 7.1x14.4m clipped-SE-corner rectangle exactly matches form.

Identity: confident — reassigned to exact-name Overture candidate 'Sussex National Bank of Seaford'; clipped corner and published coordinates converge, larger point-in candidates rightly rejected as neighbours.
