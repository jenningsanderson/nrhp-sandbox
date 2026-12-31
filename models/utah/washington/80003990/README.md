---
nrhp_ref: 80003990
name: Naegle Winery
state: utah
county: washington
city: Toquerville
address: Main and 5th Sts.
gers_id: 8299fcb6-33aa-4681-b684-394415afc8f7
overture_version: 2
status: finished
identity_held: false
lon: -113.28394879999999
lat: 37.24887225
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003990
anchor:
  lon: -113.28394879999999
  lat: 37.24887225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000301576ac2d525cc0f40e01d1dd9f4240adf13e332d525cc0321180c9d79f424055c9b6c22a525cc0d3927d46d89f4240d8eced3b2b525cc09490fe4dde9f4240301576ac2d525cc0f40e01d1dd9f4240
  bbox:
  - -113.2840377
  - 37.2487728
  - -113.2838599
  - 37.2489717
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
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

# 80003990 — Naegle Winery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1866-68 two-story coursed rubble stone winery 65x33 ft, dressed red sandstone quoins/water table/lintels, low hipped bellcast roof, moulded wood cornice with dentils, symmetrical piercing all elevations, basement winery below; photo p.1 viewed north/west elevations from northwest: five-bay long side, two floors tall windows.

## Match decision

NRHP point ~1.19 km west of winery; candidates there rejected. Reassigned to 8299fcb6 at published coords 37.24888,-113.28397 (110 S Toquer Blvd), 273 m2 trace, 20.5 m long edge vs documented 65 ft (19.8 m); size converges.
Anchor = footprint ring vertex-mean (-113.28394879999999, 37.24887225), never the NRHP point
[-113.29744041499998, 37.24863663600007]. Footprint 272.6 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 10.2 m. Eave 7.6/hip ridge 10.2 m: basement+2 stories from photo vs 19.8 m length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/4/3.5/3/3 = 3.50
Verdict: PASS
Largest discrepancy: Dressed red sandstone quoins/water table/lintels are rendered as oversize cream corner strips and wall is pale vs coursed rubble stone in photo; low hipped bellcast roof, dentiled cornice and symmetrical five-bay piercing read correctly.
footprintProblem: too-big
Regression check: Tall windows two floors in strict regular rhythm, hip roof correct, no floating features; bowtie marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Reassigned by published coords; 273 m2 trace oversize vs documented 65x33 ft (200 m2) though 20.5 m edge converges — footprintProblem too-big with fit at the 3.0 floor. All categories meet the bar.
