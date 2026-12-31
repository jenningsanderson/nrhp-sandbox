---
nrhp_ref: '93000811'
name: Tushek, John, Building
state: arkansas
county: chicot
city: Lake Village
address: 108 Main St.
gers_id: 3d62fce1-b849-46db-81b5-0b3a8d0255c3
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity held: merged 1481m2 block, corner sub-mass'
lon: -91.28260882
lat: 33.33152902
eave_height_m: 7.6
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000811
sculpt: sculpt.py
anchor:
  lon: -91.28260882
  lat: 33.33152902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006a2c06b419d256c037b4b74a66aa404055cecded14d256c067107a9164aa4040a3fe1fcc12d256c07758970975aa40401e70b8ea15d256c076c8282a76aa40409b60ee4916d256c0bff6274c73aa40406bed22f117d256c024eaaae573aa40406a2c06b419d256c037b4b74a66aa4040
  bbox:
  - -91.2828188
  - 33.3311941
  - -91.2823973
  - 33.3317311
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity held: merged 1481m2 block, corner sub-mass'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000811 — Tushek, John, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
Two-story brick Beaux-Arts vernacular commercial building, asphalt roof, east elevation three bays on 2nd floor / two tripartite retail display bays on 1st with single-pane transoms and wood bulkheads, double-leaf entrance near north end of east elevation, south elevation six bays (double windows at ends flanking four singles), 2nd-story windows with decorative metal crowns and wood louvered shutters, small oculus above each window beneath corbelled brick cornice and raised/stepped brick parapet, stone 'Tushek' sign at center of cornice, water table between floors, beveled corner entrance at far east end of south elevation.

## Match decision

Chosen score 90.0 point-in-footprint but area 1481.1m2 is a merged commercial block (39x59m); modelled documented 24m (6-bay south) x 15m (3-bay east) corner building at SE portion around NRHP point. identity_held: merged footprint.
Chosen GERS `3d62fce1-b849-46db-81b5-0b3a8d0255c3` v2, candidate score 90.0,
dist 0.0 m from its source record point, area 1481.1 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.28260882, 33.33152902), never the NRHP point [-91.28253322499995, 33.331412595000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 24.0×15.0 m
   on footprint axes (u at 168°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 7.6 m / total 8.7 m from nomination form and
story count. Wall [0.55, 0.34, 0.27, 1], roof [0.3, 0.29, 0.28, 1], accent [0.78, 0.72, 0.62, 1],
texture brick. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 93000811 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/93000811-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: merged commercial-block footprint with an inferred corner sub-mass, and the signature beveled corner entrance is missing (simplified onto the south face)
footprintProblem: merged

## Critique

Two-story brick block with flat roof, raised/stepped parapet and corbelled cornice band, water table, six south upper bays with oculus discs and window crowns, three east upper bays with oculi, tripartite display windows and Tushek sign panel capture much of Section 7. But south first-floor composition is regularized against the documented asymmetric storefronts, party-wall (west/north) windows are invented, louvered shutters are absent, and the beveled corner entry is not modelled.

## Regression / detail check

Window regularity: upper bays/oculi regular; display-window triangles in render read irregular. Silhouette: parapet/cornice correct, sign panel blank, no invented chimney/dormer.
