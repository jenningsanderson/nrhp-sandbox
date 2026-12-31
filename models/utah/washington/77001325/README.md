---
nrhp_ref: 77001325
name: St. George Temple
state: utah
county: washington
city: St. George
address: Bounded by 200 East, 300 East, 400 South, and 500 South
gers_id: bc26b2cb-d37d-4a04-b429-9d88987421b0
overture_version: 1
status: finished
identity_held: false
lon: -113.57806466250001
lat: 37.10052759166667
eave_height_m: 22.0
total_height_m: 48.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001325
anchor:
  lon: -113.57806466250001
  lat: 37.10052759166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000003af5375703655cc087dc0c37e08c4240e6ae25e403655cc087dc0c37e08c4240878fe3e203655cc07e12e9c8db8c4240cf9d054603655cc013d2bfc9db8c4240043e9a4503655cc0b48707deda8c4240a54f06a202655cc09c4539e2da8c42402eeef5a402655cc0962cdd13da8c42403d9aeac9fc645cc0f6341603da8c424020c9f66bfc645cc0a9b17389d98c4240671c3405fc645cc0916fa58dd98c42400ea6bcb1fb645cc05b9e6230da8c4240f047f6adfb645cc03161342bdb8c424079e6e5b0fb645cc0dc5ca1b4dc8c424038842a35fb645cc06b1789bfdc8c424097a36c36fb645cc05e770481df8c42405c71169bfb645cc05e770481df8c4240f030ed9bfb645cc03f3e7cf4e18c42402644aff5fb645cc0bc73cd89e28c4240089e3182fc645cc021af0793e28c4240fc1d8a02fd645cc0ec3f21f1e18c42402bfe4a42fd645cc015bfcef2e18c4240e10b93a902655cc02d019deee18c4240e10b93a902655cc0ec59c63ce18c42403af5375703655cc0579aef3be18c42403af5375703655cc087dc0c37e08c4240
  bbox:
  - -113.5783625
  - 37.1003887
  - -113.5778325
  - 37.1006645
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 77001325 — St. George Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Whitened red sandstone temple 142x96 ft incl. buttresses, 80 ft to parapet, flat roof, two stories + basement, cylindrical stair towers at east corners, central east tower 31 ft square with vane 175 ft; photo p.1 viewed (east elevation): castellated corner towers, stepped central tower with cupola, tall arched windows two levels, round windows, central arched entrance.

## Match decision

Candidate bc26b2cb named 'St. George Utah Temple', score 57.9, 3.7 m, 1174 m2; larger 3038 m2 'St. George Temple Annex' rejected by name/size. Documented 43.3x29.3 m modelled within trace.
Anchor = footprint ring vertex-mean (-113.57806466250001, 37.10052759166667), never the NRHP point
[-113.57789821799997, 37.10069743200006]. Footprint 1173.9 m2, sources
['OpenStreetMap'], name St. George Utah Temple. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 22.0 m, total 48.0 m. Parapet 22 m (80 ft spec less basement below grade), tower vane 48 m scaled from 175 ft spec/photo ratio.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.40)

Flat roof kept flat: thin panelized light slab + parapet with trim coping,
no pyramidal cap; corner stair towers white castellated (flat cap + merlons)
replacing dark cones; central cupola slender white trim cylinder + cone;
round windows enlarged. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3/4/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Documented flat roof is modelled as a dark shallow pyramidal cap, and central tower/corner stair towers have dark cone caps where photo p.1 shows white castellated towers and white cupola — flat roof not flat, silhouette caps wrong colour/form.
footprintProblem: none
Regression check: Tall arched windows two levels in strict rhythm, castellated parapet and cylindrical corner towers present, round windows small; no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named St. George Utah Temple footprint 1174 m2 vs documented 142x96 ft; whitened wall (0.95,0.94,0.91) correct, roof/cap palette wrong. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/4/4/3.5/3.5 = 3.80
Verdict: PASS
Largest discrepancy: Central cupola cap tan/conical vs white cupola in photo p.1; flat roof deck striping over-reads.
footprintProblem: none
Regression check: Stage 5 vs 3: dark pyramidal cap replaced by flat light roof, castellated white corner/central towers, tall arched windows two levels in rhythm; no floating features.
Justification: Named footprint 1174 m2 vs documented 142x96 ft modelled within; whitened wall correct. Meets pass bar.
